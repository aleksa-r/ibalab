"""Build the two pre-computed multimodal frames shipped in src/ibalab/data/assets/.

Provenance, for reproducibility (needs the sister projects and their data, not ibalab users):

* ``skippd_multimodal.parquet`` - the 20 official SKIPP'D test days (Nie et al., 2023; CC BY 4.0):
  15-minute-ahead PV target, power history, sun position and NOAA GFS features exactly as in
  skycast, plus a 64-number embedding of the three sky images: the last hidden layer of
  skycast's image-only CNN, which was trained on the SKIPP'D training years only, so these days
  were never seen by it.
* ``dsads_multimodal.parquet`` - all 9,120 windows of the Daily and Sports Activities dataset
  (Altun & Barshan; CC BY 4.0): per body unit and sensor (accelerometer, gyroscope,
  magnetometer) the mean and standard deviation of each axis, plus the 16-number motion code of
  the right-arm unit from motionprint's VAE (trained without labels on people 1-6).

Run:  python scripts/build_multimodal.py   (with skycast and motionprint installed, data cached)
"""

from pathlib import Path

import numpy as np
import pandas as pd

OUT = Path(__file__).resolve().parents[1] / "src" / "ibalab" / "data" / "assets"


def build_skippd() -> None:
    import onnx
    import onnxruntime as ort
    from skycast.data import FRAME_LAGS, HORIZON, build_samples, gfs_at, prepare
    from skycast.features import history_and_sun
    from skycast.solar import ClearSky
    from skycast.train import frames

    data = prepare()
    cases = build_samples(data.meta)
    cases = cases[cases["split"] == "test"].reset_index(drop=True)
    issue = pd.DatetimeIndex(cases["issue_time"])
    pv = data.meta["pv"].to_numpy()
    cs = ClearSky.bundled()
    hist = history_and_sun(issue, {lag: pv[cases[f"i_lag{lag}"]] for lag in FRAME_LAGS}, cs)
    gfs = gfs_at(data.gfs, issue, issue + pd.Timedelta(minutes=HORIZON)).drop(columns="gfs_age_h")
    gfs.columns = [
        "gfs_dswrf",
        "gfs_cloud_cover",
        "gfs_precipitable_water",
        "gfs_humidity",
        "gfs_temperature",
        "gfs_precipitation",
        "gfs_wind_u",
        "gfs_wind_v",
    ]

    import skycast

    model = onnx.load(Path(skycast.__file__).parent / "models" / "sky.onnx")
    hidden = onnx.helper.make_tensor_value_info("/head/head.1/Relu_output_0", onnx.TensorProto.FLOAT, None)
    model.graph.output.append(hidden)
    sess = ort.InferenceSession(model.SerializeToString(), providers=["CPUExecutionProvider"])
    rows = cases[[f"i_lag{lag}" for lag in FRAME_LAGS]].to_numpy()
    emb = []
    for s in range(0, len(rows), 512):
        x = frames(data.images, rows[s : s + 512])
        emb.append(sess.run(["/head/head.1/Relu_output_0"], {"images": x})[0])
    E = np.concatenate(emb).astype(np.float32)
    local_day = issue.tz_convert("US/Pacific").strftime("%Y-%m-%d")
    day_id = pd.factorize(local_day, sort=True)[0]
    df = pd.concat(
        [
            pd.DataFrame(
                {
                    "issue_time": issue.tz_convert("UTC").tz_localize(None),
                    "day": local_day,
                    "day_id": day_id,
                    "pv_target": pv[cases["i_target"]],
                }
            ),
            hist[
                [
                    "k_lag10",
                    "k_lag5",
                    "k_lag0",
                    "k_trend",
                    "pv_now",
                    "pv_clear_now",
                    "pv_clear_target",
                    "cos_zenith",
                    "sin_azimuth",
                    "cos_azimuth",
                ]
            ],
            gfs,
            pd.DataFrame(E, columns=[f"sky_emb_{i:02d}" for i in range(E.shape[1])]),
        ],
        axis=1,
    )
    df = df.sort_values("issue_time").reset_index(drop=True)
    df.to_parquet(OUT / "skippd_multimodal.parquet", index=False, compression="zstd")
    print("skippd", df.shape)


def build_dsads() -> None:
    from motionprint import MotionModel
    from motionprint.data import ACTIVITIES

    raw = np.load("/tmp/dsads.npy", mmap_mode="r")  # (19 activities, 8 people, 60 segments, 125, 45)
    a, p, s = raw.shape[:3]
    X = np.asarray(raw).reshape(a * p * s, 125, 45)
    units = ["torso", "right_arm", "left_arm", "right_leg", "left_leg"]
    sensors = ["acc", "gyro", "mag"]
    cols = {}
    for u, unit in enumerate(units):
        for k, sensor in enumerate(sensors):
            for j, axis in enumerate("xyz"):
                ch = X[:, :, 9 * u + 3 * k + j]
                cols[f"{unit}__{sensor}__{axis}_mean"] = ch.mean(axis=1)
                cols[f"{unit}__{sensor}__{axis}_std"] = ch.std(axis=1)
    act, person, seg = np.meshgrid(np.arange(a), np.arange(p), np.arange(s), indexing="ij")
    df = pd.DataFrame(cols).astype(np.float32)
    df.insert(0, "segment", seg.ravel() + 1)
    df.insert(0, "person", person.ravel() + 1)
    df.insert(0, "activity", np.asarray(ACTIVITIES)[act.ravel()])
    code = MotionModel().encode(X[:, :, 9:18])[0]
    for i in range(code.shape[1]):
        df[f"motion_code_{i:02d}"] = code[:, i]
    df.to_parquet(OUT / "dsads_multimodal.parquet", index=False, compression="zstd")
    print("dsads", df.shape)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    build_skippd()
    build_dsads()
