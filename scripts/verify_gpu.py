"""GPU verification for the Acer compute node.

Checks that PyTorch not only reports CUDA as available, but can actually
allocate tensors on the GPU and run computation on them.
"""

import time

import torch


def main() -> None:
    lines = []

    def report(msg: str) -> None:
        print(msg)
        lines.append(msg)

    report(f"PyTorch: {torch.__version__}")
    report(f"CUDA available: {torch.cuda.is_available()}")
    report(f"CUDA runtime version: {torch.version.cuda}")
    report(f"GPU count: {torch.cuda.device_count()}")

    if not torch.cuda.is_available():
        report("CUDA is not available - stopping here.")
        _write_artifact(lines)
        return

    device_name = torch.cuda.get_device_name(0)
    vram_gb = torch.cuda.get_device_properties(0).total_memory / 1024**3
    report(f"GPU: {device_name}")
    report(f"VRAM GB: {vram_gb:.2f}")

    # Tensor allocation test
    report("\n--- Tensor allocation test ---")
    x = torch.randn(4096, 4096, device="cuda")
    y = torch.randn(4096, 4096, device="cuda")
    report(f"Allocated x: {x.shape}, {x.device}, {x.dtype}")
    report(f"Allocated y: {y.shape}, {y.device}, {y.dtype}")

    # Matrix multiplication test
    report("\n--- Matrix multiplication test ---")
    torch.cuda.synchronize()
    start = time.perf_counter()
    z = x @ y
    torch.cuda.synchronize()
    elapsed = time.perf_counter() - start
    report(f"z = x @ y -> shape {z.shape}, device {z.device}")
    report(f"Matmul + sync execution time: {elapsed * 1000:.2f} ms")

    # GPU synchronization / correctness sanity check
    report("\n--- GPU synchronization test ---")
    checksum = z.sum().item()
    torch.cuda.synchronize()
    report(f"z.sum() = {checksum:.4f} (finite: {checksum == checksum})")

    report("\nGPU verification PASSED: tensors were allocated and computed on the GPU.")
    _write_artifact(lines)


def _write_artifact(lines: list[str]) -> None:
    import pathlib

    out_path = pathlib.Path(__file__).resolve().parent.parent / "artifacts" / "gpu_verification.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\nSaved report to {out_path}")


if __name__ == "__main__":
    main()
