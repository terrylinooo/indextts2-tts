"""Runs inside the official index-tts virtual environment. Loads IndexTTS-2.5 once, then reads every job.

stdin : {"official": "/path/index-tts", "device": "auto|xpu|cuda:0|cpu", "ref": "/abs/ref.wav",
         "jobs": [{"text": "...", "lang": "zhen", "seed": 1, "out": "/abs/path.wav"}, ...]}
stdout: one JSON event per line: {"event": "loaded", ...} / {"event": "done", "out": ..., "seed": .., "secs": ..}
"""
import json
import sys
import time

import torch


def main():
    req = json.load(sys.stdin)
    sys.path.insert(0, req["official"])
    from indextts.infer_v2_5 import IndexTTS2

    dev = req.get("device") or "auto"
    if dev == "auto":
        dev = ("cuda:0" if torch.cuda.is_available()
               else "xpu" if hasattr(torch, "xpu") and torch.xpu.is_available() else "cpu")
    ck = req["official"] + "/checkpoints"
    t0 = time.time()
    tts = IndexTTS2(cfg_path=ck + "/config.yaml", model_dir=ck, device=dev, use_bf16=dev != "cpu")
    print(json.dumps({"event": "loaded", "device": dev, "secs": round(time.time() - t0, 1)}), flush=True)
    for job in req["jobs"]:
        torch.manual_seed(job["seed"])
        t = time.time()
        tts.infer(req["ref"], job["text"], job["out"], job["lang"])
        print(json.dumps({"event": "done", "out": job["out"], "seed": job["seed"],
                          "secs": round(time.time() - t, 1)}), flush=True)


if __name__ == "__main__":
    main()
