extends Node
## Minimal GameState autoload: the only state dialogue may read/write.
## Flag-only mutations (per lane3 research §4.1); no quest logic here.

var read_sign: bool = false
var visits: int = 0
