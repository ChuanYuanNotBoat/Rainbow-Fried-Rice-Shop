# 🍚 彩虹炒饭店 | Rainbow Fried Rice Shop

在线演示：暂无（本地Python游戏）

📋 项目简介
一个基于Python+Pygame开发的像素级(伪)模拟经营游戏，旨在通过简陋的图形界面呈现特定网络文化符号。界面模拟店铺经营过程，并以仪式性展示炒饭制作作为交互高潮。

A pixel-level (pseudo) simulation management game developed with Python+Pygame, designed to present specific internet cultural symbols through a rudimentary graphical interface. The interface simulates shop management, culminating in the ceremonial display of fried rice creation.

✨ 核心功能
🎯 交互流程
状态化按钮控制 - 按钮在不同交互阶段呈现明确的状态变化（有时会卡住）Stateful Button Control - Clear state transitions across interaction phases (sometimes gets stuck)
炒饭制作动画 - 模拟厨房环境的加载指示器（其实就是颜色块移动）Fried Rice Making Animation - Kitchen-inspired loading indicator (essentially color blocks moving)
动态顾客生成 - 生成带有随机喜好的像素顾客并执行预设对话 Dynamic Customer Generation - Creates pixel customers with random preferences and preset dialogues
自动存档管理 - 游戏崩溃前自动（可能）保存进度 Automatic Save Management - Automatically (possibly) saves progress before crashes

🎨 视觉设计
复古像素UI界面 - 采用16色、低分辨率效果和非响应式布局 Retro Pixel UI Interface - Utilizes 16 colors, low-resolution effects, and non-responsive layout
卡顿动画过渡 - 所有状态变化均包含可能的卡顿过渡 Stuttering Animation Transitions - All state changes include potential stuttering transitions
固定布局 - 完美不适配从桌面到移动设备的各类屏幕尺寸 Fixed Layout - Perfectly not adapts to various screen sizes from desktop to mobile

🍽️ 游戏系统
炒饭配方系统 - 6种配料组合（实际只有颜色区别）Fried Rice Recipe System - 6 ingredient combinations (actually only color differences)
顾客偏好系统 - 8种顾客类型（实际只有文本区别）Customer Preference System - 8 customer types (actually only text differences)
经济管理系统 - 简单的资金计算（加减法级别）Economic Management System - Simple fund calculation (addition and subtraction level)
心情/声誉系统 - 两个永远在波动的进度条 Mood/Reputation System - Two constantly fluctuating progress bars

🚀 使用说明
基础操作
克隆仓库并安装依赖 Clone the repository and install dependencies
运行main.py文件 Run the main.py file
点击屏幕上任何看起来像按钮的东西 Click anything on the screen that looks like a button
等待游戏加载（可能需要一段时间） Wait for the game to load (may take a while)
预期效果
点击后可能进入游戏也可能卡死 Game may start or freeze after clicking
"彩虹炒饭"以像素形式呈现并配上随机价格 "Rainbow Fried Rice" appears in pixel form with random price
顾客带着模糊的偏好出现并可能满意或生气 Customers appear with vague preferences and may be satisfied or angry
游戏在不可预测的时间点可能崩溃 Game may crash at unpredictable times

🐛 已知缺陷
图形渲染 - 依赖系统字体，没有字体时显示方块 Graphics Rendering - Depends on system fonts, displays squares when fonts are missing
存档系统 - JSON格式存储，手动编辑可能导致奇妙后果 Save System - JSON format storage, manual editing may lead to wonderful consequences
性能表现 - 在低配电脑上可能体验到时间倒流 Performance - May experience time reversal on low-end computers
代码质量 - 面向过程与面向对象的奇妙混合 Code Quality - Wonderful mix of procedural and object-oriented

📱 兼容性
勉强支持环境
现代操作系统 - Windows, macOS, Linux (理论上) Modern Operating Systems - Windows, macOS, Linux (theoretically)
Python 3.8+ - 更低版本可能触发未知错误 Python 3.8+ - Lower versions may trigger unknown errors
Pygame 2.5+ - 更旧版本可能无法运行 Pygame 2.5+ - Older versions may not run

📄 技术概览
实现方式
底层技术 - Python 3, Pygame 2, JSON, 暴力调试 Low-level Technologies - Python 3, Pygame 2, JSON, brute-force debugging
设计原则 - 能用就行、出了问题就重启 Design Principles - Works is enough, restart when problems occur
性能优化 - 没有优化就是最好的优化 Performance Optimization - No optimization is the best optimization

🔗 关联项目
彩虹奶奶vivo50 - 同系列（？）网络文化衍生作品 Rainbow Grandma vivo50 - Same series (?) internet cultural derivative work
在线演示：https://chuanyuannotboat.github.io/rainbow_vivo_50/rainbow.html

⁉️ 关于
《彩虹炒饭店》是一个用Python+Pygame开发的模拟经营游戏。扮演彩虹老板娘经营炒饭店铺，为不同顾客推荐合适的炒饭，管理店铺运营。游戏没有精美的彩虹主题UI、完整的丢档系统和不丰富的顾客互动。

Rainbow Fried Rice Shop is a simulation management game developed with Python+Pygame. Play as the Rainbow shopkeeper to run a fried rice shop, recommend suitable fried rice to different customers, and manage shop operations. The game does not have a beautiful rainbow-themed UI, a complete save system, or rich customer interactions. 

项目灵感源自网络文化现象与生活观察，代码灵感源自Stack Overflow。
Project inspired by internet cultural phenomena and life observations, code inspired by Stack Overflow.
