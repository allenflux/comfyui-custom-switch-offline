# Custom Switch · Node index

[Back to README](../README.en.md) · [简体中文](../docs-cn/nodes.md)

Nodes are grouped by ComfyUI menu. Select a node for its wiring diagram, parameters and outputs. Use the exact `class_type` in API workflows.

Solid lines indicate required inputs and outputs. Dashed lines indicate optional inputs. Diagrams show up to four ports per group. The tables list every port in order.

<a name="group-1"></a>

### Logic

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Automatic Image Switch (3 inputs)](ports-01.md#node-1) | `AutomaticImageSwitcher` | 0 / 3 | `IMAGE` |
| [Orchestrator Group Bypasser](ports-01.md#node-2) | `OrchestratorNodeGroupBypasser` | 0 / 0 | Output node |
| [Orchestrator Group Muter](ports-01.md#node-3) | `OrchestratorNodeGroupMuter` | 0 / 0 | Output node |
| [OrchestratorNode Bypass autoconfig](ports-01.md#node-4) | `OrchestratorNodeToogle` | 0 / 0 | Output node |
| [OrchestratorNode Muter autoconfig](ports-01.md#node-5) | `OrchestratorNodeMuter` | 0 / 0 | Output node |
