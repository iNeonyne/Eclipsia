extends SceneTree
## EF9 headless-metrics report entry point:
##   blazium --headless --path game -s scripts/hd2d/ef9_report_main.gd
## Prints the arm matrix + derived metrics as JSON. Visual/device/
## user verdicts are NOT RUN in every row by construction (04 EF9).


func _init() -> void:
	var probe := preload("res://scripts/hd2d/ef9_probe.gd")
	print(JSON.stringify(probe.report(), "\t"))
	quit(0)
