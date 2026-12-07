# Python 包分发格式（Package Formats）

> 本文档是对 Python Packaging User Guide「Package Formats」页面的中文整理与技术笔记，并非原文逐字转载。  
> 原文标题：**Package Formats**  
> 原文地址：https://packaging.python.org/en/latest/discussions/package-formats/  
> 原作者/维护方：Python Packaging Authority（PyPA）  
> 版权与许可：请以原页面及 PyPA 文档仓库当前公布的许可声明为准；后续转载、修改或再分发应保留来源、作者和许可信息。

## 1. Python 包的两种主要分发格式

Python 包索引（例如 PyPI）主要提供：

- **Source Distribution（sdist）**：源码分发包，通常为 `.tar.gz`。
- **Wheel（`.whl`）**：构建后的分发包，安装时可直接展开到目标环境。

发布到 PyPI 或其他包索引时，通常应同时上传 sdist 和适用的 wheel，以兼顾源码可用性与安装效率。

## 2. Source Distribution（sdist）

sdist 是包含项目原始源码及构建所需元数据的归档文件。常见形式为：

```text
package_name-version.tar.gz
```

归档中通常包含 `PKG-INFO` 元数据文件。该文件遵循 Python Core Metadata 规范，一般由构建后端生成，不建议手工编写。

当 pip 找不到适用于当前环境的 wheel 时，通常会下载 sdist，再调用项目指定的构建后端构建 wheel，最后安装 wheel。Linux 发行版、Conda、Homebrew、MacPorts 等下游打包者也可能直接使用 sdist。

查看归档内容：

```bash
tar -xvf package_name-version.tar.gz
```

也可以使用 Python 标准库 `tarfile` 模块。

## 3. Wheel 分发包

Wheel 包含安装项目所需的文件，格式为 ZIP。对于包含 C、C++、Rust 等扩展模块的项目，wheel 可能包含已经编译的二进制文件，因此通常与操作系统、处理器架构、Python 版本或 ABI 有关。

一个项目版本通常只有一个 sdist，但可能需要发布多个 wheel，以覆盖不同平台和解释器组合。

纯 Python 项目通常可以发布一个跨平台 wheel。常见文件名：

```text
package_name-version-python_tag-abi_tag-platform_tag.whl
```

例如：

```text
pip-23.3.1-py3-none-any.whl
```

其中：

- `py3`：适用于 Python 3 实现。
- `none`：不依赖特定 Python ABI。
- `any`：不限定操作系统或平台。

Wheel 内部通常包含项目文件和一个 `package_name-version.dist-info` 目录。该目录含有 `METADATA`、`RECORD` 等元数据文件。`RECORD` 会记录 wheel 中的文件及其哈希，用于完整性检查。

Wheel 只应包含安装所需的内容；测试和文档通常不应放入 wheel，但可以包含在 sdist 中。即使是纯 Python 项目，发布 wheel 也能减少用户安装时的构建步骤，并通常缩小下载体积。

检查 wheel：

```bash
python -m zipfile -l package_name-version.whl
```

也可以使用 `unzip`、PowerShell 的 `Expand-Archive` 或 Python 的 `zipfile` 模块。

## 4. Egg 格式

Egg 是较早期的 Python 包格式，已被 wheel 取代，不应再用于新项目分发。Wheel 于 2012 年通过 PEP 427 引入；Egg 更早由 Setuptools 引入。

主要差异：

| 项目 | Wheel | Egg |
|---|---|---|
| 标准化 | 有正式规范 | 没有同等的正式标准 |
| 元数据目录 | `.dist-info` | `.egg-info` |
| 文件名 | 包含 Python、ABI、平台兼容标签 | 兼容性表达能力较弱 |
| 设计用途 | 分发安装包 | 曾同时承担分发和运行时导入用途 |

PyPI 自 2023 年 8 月起拒绝上传 egg 文件。新项目应使用 sdist 和 wheel。

## 5. 发布建议

- 同时构建并发布 sdist 与 wheel。
- 对含有原生扩展的项目，按目标 Python、ABI、操作系统和架构构建相应 wheel。
- 在发布前检查 sdist 是否包含构建所需文件。
- 检查 wheel 是否只包含运行时安装需要的文件。
- 使用 PyPI 项目页面或下载后的归档验证实际发布产物。

## 6. 与本仓库支付服务的关系

本仓库主要承载支付服务代码。若后续使用 Python 编写支付宝接口适配器、签名验签工具或回调处理服务，可按上述格式打包内部公共模块：

- 开发与源码分发：保留 sdist，便于审计和下游构建。
- 常规部署：优先安装适配当前运行环境的 wheel。
- 含有 C 扩展的依赖：确认 wheel 的平台标签与部署环境一致。
- 发布前：检查包内不得包含支付宝私钥、应用密钥、证书私密内容或生产环境变量。

## 来源

- Python Packaging User Guide — Package Formats：  
  https://packaging.python.org/en/latest/discussions/package-formats/
- Python Packaging Authority（PyPA）：  
  https://github.com/pypa
- Python wheel specification：  
  https://packaging.python.org/en/latest/specifications/binary-distribution-format/
- Python source distribution specification：  
  https://packaging.python.org/en/latest/specifications/source-distribution-format/

**维护说明：** 本文为中文整理笔记。规范细节可能更新；遇到兼容性或发布问题时，应以 PyPA 官方文档和规范页面为准。
