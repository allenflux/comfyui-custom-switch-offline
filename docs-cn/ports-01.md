# ComfyUI\_Custom\_Switch · 接线图册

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

```mermaid
flowchart LR
    N["Automatic Image Switch (3 inputs)"]
    B["image_1 · IMAGE<br/>image_2 · IMAGE<br/>image_3 · IMAGE"] -->|可选| N
    N -->|输出| Z["IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 可选 | `image_1` | `IMAGE` | 图像批次 |
| 可选 | `image_2` | `IMAGE` | 图像批次 |
| 可选 | `image_3` | `IMAGE` | 图像批次 |
| 输出 1 | `IMAGE` | `IMAGE` | 图像批次 |

<a name="node-2"></a>

### Orchestrator Group Bypasser

工作流标识 `OrchestratorNodeGroupBypasser`　·　菜单 `Logic`

```mermaid
flowchart LR
    N["Orchestrator Group Bypasser"]
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

可作为工作流执行终点。

<a name="node-3"></a>

### Orchestrator Group Muter

工作流标识 `OrchestratorNodeGroupMuter`　·　菜单 `Logic`

```mermaid
flowchart LR
    N["Orchestrator Group Muter"]
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

可作为工作流执行终点。

<a name="node-4"></a>

### OrchestratorNode Bypass autoconfig

工作流标识 `OrchestratorNodeToogle`　·　菜单 `Logic`

```mermaid
flowchart LR
    N["OrchestratorNode Bypass autoconfig"]
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

可作为工作流执行终点。

<a name="node-5"></a>

### OrchestratorNode Muter autoconfig

工作流标识 `OrchestratorNodeMuter`　·　菜单 `Logic`

```mermaid
flowchart LR
    N["OrchestratorNode Muter autoconfig"]
    N --> Z["执行终点"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

可作为工作流执行终点。

[返回节点索引](../README.md#catalog)
