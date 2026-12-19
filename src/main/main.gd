extends Control

## 启动场景：当前只负责显示工程占位标题，后续在此接入主菜单与游戏流程。

@onready var title_label: Label = %TitleLabel


func _ready() -> void:
	title_label.text = str(ProjectSettings.get_setting("application/config/name", "集邮"))
