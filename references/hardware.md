# Hardware and engines

`setup` defaults to `audiocpp` with `--backend auto`: CUDA on NVIDIA with `nvcc`, otherwise Vulkan with a detected GPU or CPU without one. On macOS it selects Metal. audio.cpp needs git, cmake and a C++ compiler. The Q8 GGUF model takes 3.5 GB plus space for source and build files.

| Engine | Hardware | Setup |
|---|---|---|
| `audiocpp` + `vulkan` | Intel/AMD integrated graphics or NVIDIA | `--backend vulkan`; needs Vulkan headers and `glslc` |
| `audiocpp` + `cuda` | NVIDIA with CUDA toolkit | `setup --backend cuda` |
| `audiocpp` + `metal` | Mac with Apple Silicon or Intel | `setup` on macOS; needs Xcode Command Line Tools and CMake |
| `audiocpp` + `cpu` | x86-64 Linux CPU | `setup --backend cpu` |
| `python` + `xpu` | Intel GPU, PyTorch XPU, bf16 | `setup --engine python --device xpu` |
| `python` + `cuda` | NVIDIA | `setup --engine python --device cuda`; upstream pins CUDA PyTorch |
| `python` + `cpu` | CPU | `setup --engine python --device cpu` |

The `python` engine runs on Linux only. Python setup needs git and [uv](https://docs.astral.sh/uv/). The default device is CUDA on NVIDIA, XPU on Intel, CPU otherwise. PyTorch and dependencies take several GB before weights and helper models. `setup --engine python` shows the weight size when available. Add `--offline` to skip the size query and `--json` for a JSON plan.

## macOS

Setup builds audio.cpp with its Metal script (`scripts/build_metal.sh`) into `build/macos-metal-release`. Install the tools first:

```bash
xcode-select --install
brew install cmake ffmpeg
```

Or install audio.cpp from Homebrew. Setup then reuses that `audiocpp_cli` and only downloads the model:

```bash
brew tap 0xShug0/audio-cpp
brew trust 0xShug0/audio-cpp
brew install audio-cpp
```

IndexTTS is slow on Metal: audio.cpp reports a real-time factor of about 2.2 on an Apple M4 Pro, so a line takes about twice its spoken length.

## Measured speed

Intel Core Ultra 5 322 laptop with integrated graphics. Batch lines with `--jobs` to share model loading.

| Engine | Per line | First run |
|---|---|---|
| audio.cpp, Vulkan, Q8 GGUF | 27–40 s, about 45 s with emotion | Offline once installed |
| Official Python, Intel XPU, bf16 | 25–38 s | About 30 min once: 16 min to load and download helpers (including w2v-bert-2.0), 14 min for the first line |

## Paths and overrides

- `~/.local/share/indextts2-tts` holds `audio.cpp/`, `index-tts/`, `uv-cache/`, `hf-cache/`, `venv-tools/` (OpenCC) and `state.json`. Override with `INDEXTTS2_TTS_HOME` (alias `INDEXTTS2_HOME`). `HF_HOME` overrides the Hugging Face cache.
- `AUDIOCPP_HOME` points to an existing checkout. Setup reuses a matching build with IndexTTS. `AUDIOCPP_CLI` and `INDEXTTS2_MODEL` override the binary and model. `AUDIOCPP_REF` selects the revision (default and benchmark revision `d09b2d78`).
- `clone` uses the last installed engine and backend or device unless overridden. Without saved settings it uses `audiocpp` and `AUDIOCPP_BACKEND`, or Vulkan (Metal on macOS). For Python, use `--device xpu`, `cuda:0` or `cpu` to override auto detection.
