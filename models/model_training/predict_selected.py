"""SmartAdder inference for trusted locally saved model artifacts."""
from pathlib import Path
import json
import joblib
import numpy as np
import pandas as pd

def predict_selected(designs, model_dir=None):
    model_dir = Path(model_dir) if model_dir is not None else Path(__file__).parent
    meta = json.loads((model_dir / "model_manifest.json").read_text(encoding="utf-8"))
    x = pd.DataFrame(designs).copy()
    for col in ["Bit_Width", "Approx_Bits"]:
        v = pd.to_numeric(x[col], errors="raise")
        if not np.isfinite(v).all() or not (v == np.floor(v)).all():
            raise ValueError(f"Invalid integer column: {col}")
        x[col] = v.astype(int)
    if not x.Architecture.isin(meta["architectures"]).all():
        raise ValueError("Unknown architecture")
    if not (x.Bit_Width.between(8,64) & x.Bit_Width.mod(2).eq(0) & x.Approx_Bits.ge(0) & x.Approx_Bits.lt(x.Bit_Width)).all():
        raise ValueError("Outside supported bit-width/approximation range")
    if not (x.Approx_Bits.eq(0) == x.Architecture.isin(["RCA","CLA"])).all():
        raise ValueError("Invalid exact/approximate architecture configuration")
    if not x.loc[x.Architecture.eq("CLA"),"Bit_Width"].mod(4).eq(0).all():
        raise ValueError("CLA requires a width divisible by four")
    x["Approx_Ratio"] = x.Approx_Bits / x.Bit_Width
    x["Exact_Bits"] = x.Bit_Width - x.Approx_Bits
    out = x[["Architecture","Bit_Width","Approx_Bits"]].copy()
    for target, info in meta["artifacts"].items():
        est = joblib.load(model_dir / info["file"])
        p = np.asarray(est.predict(x[meta["features"]]), dtype=float).reshape(-1)
        if not np.isfinite(p).all():
            raise ValueError(f"Non-finite prediction: {target}")
        p = np.maximum(p,0.0)
        if target == "Error_Rate_pct": p = np.minimum(p,100.0)
        elif target == "NMED": p = np.minimum(p,1.0)
        elif target in meta["log_targets"]: p = np.minimum(p,2*(np.exp2(x.Bit_Width.to_numpy(dtype=float))-1))
        if target in meta["error_targets"]: p[x.Approx_Bits.to_numpy()==0]=0.0
        out[target] = p
    return out
