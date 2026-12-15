# Custom Switch

[简体中文](README.md) · English

## About

Switch between image inputs and bypass or mute entire node groups when comparing processing branches.

**Features**

- Switch automatically between image inputs
- Mute individual nodes or entire groups
- Bypass a group of nodes as a unit

<a name="catalog"></a>

[Browse all 5 nodes and wiring diagrams](docs-en/nodes.md)

## Examples

<details>
<summary>Bypass node groups to compare results</summary>

1. Prepare two processing branches.
2. Group each branch.
3. Toggle the group bypass.
4. Compare the results.

Nodes · [Orchestrator Group Bypasser](docs-en/ports-01.md#node-2)

![Bypass node groups to compare results (Chinese diagram)](docs-cn/art/workflow.svg)

![Orchestrator Group Bypasser wiring diagram](docs-cn/art/node-002.svg)

</details>

<details>
<summary>Fallback image input</summary>

Only `image_2` receives a solid image, testing automatic selection when the first input is empty.

Example node · [Automatic Image Switch (3 inputs)](docs-en/ports-01.md#node-1)

![Fallback image input](docs-cn/art/node-001.svg)

</details>

## ComfyUI workflow

[Fallback image input · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/017-fallback-image.json)

The preview should measure `96 × 64` pixels.

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install comfyui-custom-switch-offline@2.0.4 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `Orchestrator Group Bypasser`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

---

[Packaging](PACKAGING.md) · [License](LICENSE) · [Original documentation](README.md#original)
