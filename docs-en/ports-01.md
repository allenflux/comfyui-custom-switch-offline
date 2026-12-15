# Custom Switch · Node reference

[Node index](nodes.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [Automatic Image Switch (3 inputs)](#node-1) | `AutomaticImageSwitcher` | 0 / 3 | `IMAGE` |
| [Orchestrator Group Bypasser](#node-2) | `OrchestratorNodeGroupBypasser` | 0 / 0 | Output node |
| [Orchestrator Group Muter](#node-3) | `OrchestratorNodeGroupMuter` | 0 / 0 | Output node |
| [OrchestratorNode Bypass autoconfig](#node-4) | `OrchestratorNodeToogle` | 0 / 0 | Output node |
| [OrchestratorNode Muter autoconfig](#node-5) | `OrchestratorNodeMuter` | 0 / 0 | Output node |

<a name="node-1"></a>

### Automatic Image Switch (3 inputs)

Workflow ID `AutomaticImageSwitcher` · Menu `Logic`

![Automatic Image Switch (3 inputs) · wiring diagram](../docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Optional | `image_1` | `IMAGE` | Image batch |
| Optional | `image_2` | `IMAGE` | Image batch |
| Optional | `image_3` | `IMAGE` | Image batch |
| Output 1 | `IMAGE` | `IMAGE` | Image batch |

<a name="node-2"></a>

### Orchestrator Group Bypasser

Workflow ID `OrchestratorNodeGroupBypasser` · Menu `Logic`

![Orchestrator Group Bypasser · wiring diagram](../docs-cn/art/node-002.svg)

This node can serve as a workflow output.

<a name="node-3"></a>

### Orchestrator Group Muter

Workflow ID `OrchestratorNodeGroupMuter` · Menu `Logic`

![Orchestrator Group Muter · wiring diagram](../docs-cn/art/node-003.svg)

This node can serve as a workflow output.

<a name="node-4"></a>

### OrchestratorNode Bypass autoconfig

Workflow ID `OrchestratorNodeToogle` · Menu `Logic`

![OrchestratorNode Bypass autoconfig · wiring diagram](../docs-cn/art/node-004.svg)

This node can serve as a workflow output.

<a name="node-5"></a>

### OrchestratorNode Muter autoconfig

Workflow ID `OrchestratorNodeMuter` · Menu `Logic`

![OrchestratorNode Muter autoconfig · wiring diagram](../docs-cn/art/node-005.svg)

This node can serve as a workflow output.

[Node index](nodes.md)
