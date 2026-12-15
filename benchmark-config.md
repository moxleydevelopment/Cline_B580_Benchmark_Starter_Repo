# Benchmark Configuration

Keep these constant within a comparison pair.

- Backend: record Vulkan/SYCL and version
- Context passes: 16,384 then 32,768
- Cline Compact Prompt: ON
- Thinking: OFF for baseline; optional second pass
- Vision/mmproj: OFF
- Flash Attention: record actual setting
- KV cache type: record actual setting
- Monitors/background apps: keep constant
- New Cline conversation for every run
- Three repetitions per model/test when doing a decision-quality comparison
