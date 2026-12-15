# Custom Switch

简体中文 · [English](README.en.md)

## 简介

在多路图像输入间切换，并通过画布控件管理单个节点或整组节点的停用与旁路状态。

**主要功能**

- 在多路图像输入之间自动切换
- 分别控制节点或节点组的停用状态
- 为整组节点设置旁路

<a name="catalog"></a>

[查看全部 5 个节点及接线图](docs-cn/nodes.md)

## 示例

<details>
<summary>切换节点组旁路对比效果</summary>

把两套后处理方案分别放入节点组，用画布控件切换旁路或停用状态。固定输入图像后，就能直接比较不同处理步骤的效果。

相关节点　[Orchestrator Group Bypasser](docs-cn/ports-01.md#node-2)

![切换节点组旁路对比效果](docs-cn/art/workflow.svg)

![Orchestrator Group Bypasser 接线图](docs-cn/art/node-002.svg)

</details>

<details>
<summary>备用图像输入</summary>

只接入 `image_2`，用纯色图检查首路输入缺失时的自动切换。

示例节点　[Automatic Image Switch (3 inputs)](docs-cn/ports-01.md#node-1)

![备用图像输入](docs-cn/art/node-001.svg)

</details>

## ComfyUI 工作流

[备用图像输入 · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/017-fallback-image.json)

预览图尺寸应为 `96 × 64` 像素。

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install comfyui-custom-switch-offline@2.0.4 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `Orchestrator Group Bypasser`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.48.1。

---

[打包说明](PACKAGING.md) · [许可协议](LICENSE)

<a name="original"></a>

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# comfyui-custom-switch-offline

Offline-ready, memory-guarded repackaging of [ComfyUI_Custom_Switch](https://github.com/tritant/ComfyUI_Custom_Switch.git) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`1` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `0` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `0` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `0` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Local static assets**: all local / no remote runtime assets; stripped `0` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: none required.


</details>
