# Custom Switch · 接线图册

[返回节点索引](../README.md#catalog)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [Automatic Image Switch (3 inputs)](#node-1) | `AutomaticImageSwitcher` | 0 / 3 | `IMAGE` |
| [Orchestrator Group Bypasser](#node-2) | `OrchestratorNodeGroupBypasser` | 0 / 0 | 执行终点 |
| [Orchestrator Group Muter](#node-3) | `OrchestratorNodeGroupMuter` | 0 / 0 | 执行终点 |
| [OrchestratorNode Bypass autoconfig](#node-4) | `OrchestratorNodeToogle` | 0 / 0 | 执行终点 |
| [OrchestratorNode Muter autoconfig](#node-5) | `OrchestratorNodeMuter` | 0 / 0 | 执行终点 |

<a name="node-1"></a>

### Automatic Image Switch (3 inputs)

工作流标识 `AutomaticImageSwitcher`　·　菜单 `Logic`

![Automatic Image Switch (3 inputs) · 接线图](art/node-001.svg)

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `image_1` | `IMAGE` | 图像批次 |
| 可选 | `image_2` | `IMAGE` | 图像批次 |
| 可选 | `image_3` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-2"></a>

### Orchestrator Group Bypasser

工作流标识 `OrchestratorNodeGroupBypasser`　·　菜单 `Logic`

![Orchestrator Group Bypasser · 接线图](art/node-002.svg)

可作为工作流执行终点。

<a name="node-3"></a>

### Orchestrator Group Muter

工作流标识 `OrchestratorNodeGroupMuter`　·　菜单 `Logic`

![Orchestrator Group Muter · 接线图](art/node-003.svg)

可作为工作流执行终点。

<a name="node-4"></a>

### OrchestratorNode Bypass autoconfig

工作流标识 `OrchestratorNodeToogle`　·　菜单 `Logic`

![OrchestratorNode Bypass autoconfig · 接线图](art/node-004.svg)

可作为工作流执行终点。

<a name="node-5"></a>

### OrchestratorNode Muter autoconfig

工作流标识 `OrchestratorNodeMuter`　·　菜单 `Logic`

![OrchestratorNode Muter autoconfig · 接线图](art/node-005.svg)

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)
