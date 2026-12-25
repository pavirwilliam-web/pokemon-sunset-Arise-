extends Node2D

# Projet X : prototype autonome. Visuels temporaires dessinés en pixel-art
# par le code afin de ne dépendre d'aucune ressource de Pokémon Sunset Arise.

const MAP_SIZE := Vector2(480.0, 270.0)
const PLAYER_SPEED := 105.0
const PLAYER_RADIUS := 5.0
const JOY_RADIUS := 42.0
const BUTTON_RADIUS := 34.0

var player_position := Vector2(238.0, 156.0)
var move_input := Vector2.ZERO
var facing := Vector2.DOWN
var walk_clock := 0.0
var joystick_touch := -1
var joystick_origin := Vector2(72.0, 205.0)
var joystick_vector := Vector2.ZERO
var action_touch := -1
var message := "Bienvenue dans Projet X !"
var message_timer := 3.0

# Obstacles statiques : position et rayon.
var obstacles: Array[Vector3] = [
    Vector3(82, 66, 18), Vector3(138, 42, 14),
    Vector3(350, 58, 19), Vector3(412, 105, 15),
    Vector3(105, 205, 12), Vector3(365, 205, 17),
    Vector3(285, 92, 10), Vector3(190, 220, 13)
]

func _ready() -> void:
    get_viewport().size_changed.connect(queue_redraw)
    _update_joystick_origin()
    queue_redraw()

func _process(delta: float) -> void:
    _update_joystick_origin()
    move_input = _get_movement_input()
    if move_input.length() > 1.0:
        move_input = move_input.normalized()
    if move_input.length() > 0.08:
        facing = move_input.normalized()
        walk_clock += delta * 10.0
        var candidate := player_position + move_input * PLAYER_SPEED * delta
        if not _collides(candidate):
            player_position = candidate
        else:
            var x_candidate := Vector2(candidate.x, player_position.y)
            var y_candidate := Vector2(player_position.x, candidate.y)
            if not _collides(x_candidate):
                player_position.x = x_candidate.x
            if not _collides(y_candidate):
                player_position.y = y_candidate.y
    else:
        walk_clock = 0.0
    if message_timer > 0.0:
        message_timer = maxf(0.0, message_timer - delta)
    queue_redraw()

func _get_movement_input() -> Vector2:
    var keyboard := Vector2.ZERO
    if Input.is_key_pressed(KEY_LEFT) or Input.is_key_pressed(KEY_A) or Input.is_key_pressed(KEY_Q):
        keyboard.x -= 1.0
    if Input.is_key_pressed(KEY_RIGHT) or Input.is_key_pressed(KEY_D):
        keyboard.x += 1.0
    if Input.is_key_pressed(KEY_UP) or Input.is_key_pressed(KEY_W) or Input.is_key_pressed(KEY_Z):
        keyboard.y -= 1.0
    if Input.is_key_pressed(KEY_DOWN) or Input.is_key_pressed(KEY_S):
        keyboard.y += 1.0
    if keyboard.length() > 0.05:
        return keyboard.normalized()
    return joystick_vector

func _collides(point: Vector2) -> bool:
    if point.x < 12.0 or point.y < 14.0 or point.x > MAP_SIZE.x - 12.0 or point.y > MAP_SIZE.y - 12.0:
        return true
    for obstacle in obstacles:
        var center := Vector2(obstacle.x, obstacle.y)
        if point.distance_to(center) < obstacle.z + PLAYER_RADIUS:
            return true
    return false

func _update_joystick_origin() -> void:
    var viewport_size := get_viewport_rect().size
    # La scène utilise une base logique 480x270 ; les contrôles restent ancrés aux coins.
    joystick_origin = Vector2(72.0, 205.0)

func _input(event: InputEvent) -> void:
    if event is InputEventScreenTouch:
        var pos := _to_logical(event.position)
        if event.pressed:
            if pos.distance_to(Vector2(425, 210)) < 48.0:
                action_touch = event.index
                _interact()
                get_viewport().set_input_as_handled()
            elif pos.x < 155.0 and pos.y > 125.0:
                joystick_touch = event.index
                _set_joystick(pos)
                get_viewport().set_input_as_handled()
        else:
            if event.index == joystick_touch:
                joystick_touch = -1
                joystick_vector = Vector2.ZERO
            if event.index == action_touch:
                action_touch = -1
    elif event is InputEventScreenDrag:
        if event.index == joystick_touch:
            _set_joystick(_to_logical(event.position))
            get_viewport().set_input_as_handled()
    elif event is InputEventMouseButton and event.button_index == MOUSE_BUTTON_LEFT:
        var pos := _to_logical(event.position)
        if event.pressed:
            if pos.distance_to(Vector2(425, 210)) < 48.0:
                _interact()
            elif pos.x < 155.0 and pos.y > 125.0:
                joystick_touch = 999
                _set_joystick(pos)
        elif joystick_touch == 999:
            joystick_touch = -1
            joystick_vector = Vector2.ZERO
    elif event is InputEventMouseMotion and joystick_touch == 999 and Input.is_mouse_button_pressed(MOUSE_BUTTON_LEFT):
        _set_joystick(_to_logical(event.position))

func _to_logical(screen_pos: Vector2) -> Vector2:
    var rect := get_viewport_rect().size
    return Vector2(screen_pos.x * MAP_SIZE.x / rect.x, screen_pos.y * MAP_SIZE.y / rect.y)

func _set_joystick(pos: Vector2) -> void:
    var delta := pos - joystick_origin
    if delta.length() > JOY_RADIUS:
        delta = delta.normalized() * JOY_RADIUS
    joystick_vector = delta / JOY_RADIUS

func _interact() -> void:
    var nearest_distance := 99999.0
    var nearest_name := ""
    for i in range(obstacles.size()):
        var obstacle := obstacles[i]
        var distance := player_position.distance_to(Vector2(obstacle.x, obstacle.y))
        if distance < obstacle.z + 34.0 and distance < nearest_distance:
            nearest_distance = distance
            nearest_name = "l'arbre" if i in [0, 1, 2, 3, 4, 5] else "le rocher"
    if nearest_name == "":
        message = "Rien à proximité."
    else:
        message = "Tu examines " + nearest_name + "."
    message_timer = 2.2

func _draw() -> void:
    _draw_world()
    _draw_player()
    _draw_controls()
    if message_timer > 0.0:
        _draw_message()

func _draw_world() -> void:
    draw_rect(Rect2(Vector2.ZERO, MAP_SIZE), Color("#6f9e55"))
    # petites touffes d'herbe en pixels, motif déterministe
    for y in range(18, 265, 13):
        for x in range(8 + (y % 3) * 4, 475, 19):
            draw_rect(Rect2(Vector2(x, y), Vector2(2, 2)), Color("#83ad61"))
    # clairière centrale
    draw_rect(Rect2(165, 105, 145, 90), Color("#79a85d"))
    # bordure discrète
    draw_rect(Rect2(0, 0, 480, 5), Color("#456f43"))
    draw_rect(Rect2(0, 265, 480, 5), Color("#456f43"))
    draw_rect(Rect2(0, 0, 5, 270), Color("#456f43"))
    draw_rect(Rect2(475, 0, 5, 270), Color("#456f43"))
    for i in range(obstacles.size()):
        var o := obstacles[i]
        if i in [0, 1, 2, 3, 4, 5]:
            _draw_tree(Vector2(o.x, o.y), o.z)
        else:
            _draw_rock(Vector2(o.x, o.y), o.z)

func _draw_tree(p: Vector2, r: float) -> void:
    # ombre et tronc
    draw_rect(Rect2(p.x - 4, p.y + r * 0.35, 9, 13), Color("#754a2d"))
    draw_rect(Rect2(p.x - 2, p.y + r * 0.35 + 2, 4, 9), Color("#98613a"))
    draw_circle(p + Vector2(0, -2), r, Color("#315f3b"))
    draw_circle(p + Vector2(-r * 0.35, -r * 0.25), r * 0.65, Color("#427a43"))
    draw_circle(p + Vector2(r * 0.32, -r * 0.18), r * 0.62, Color("#4d8848"))
    draw_rect(Rect2(p.x - 5, p.y - r * 0.65, 7, 5), Color("#75a957"))

func _draw_rock(p: Vector2, r: float) -> void:
    draw_circle(p + Vector2(1, 3), r, Color("#53635b"))
    draw_circle(p, r * 0.86, Color("#87948a"))
    draw_rect(Rect2(p.x - r * 0.35, p.y - r * 0.48, r * 0.55, 4), Color("#b2b9a9"))

func _draw_player() -> void:
    var step := 0
    if move_input.length() > 0.08:
        step = int(floor(walk_clock)) % 2
    var p := player_position
    draw_ellipse_placeholder(p + Vector2(0, 8), Vector2(8, 3), Color(0, 0, 0, 0.25))
    # pieds animés
    var foot_shift := 2 if step == 1 and move_input.length() > 0.08 else 0
    draw_rect(Rect2(p.x - 5, p.y + 3, 4, 6 + foot_shift), Color("#493b35"))
    draw_rect(Rect2(p.x + 1, p.y + 3, 4, 6 + (2 - foot_shift if move_input.length() > 0.08 else 0)), Color("#493b35"))
    # corps, bras et tête
    draw_rect(Rect2(p.x - 7, p.y - 5, 14, 12), Color("#315f91"))
    draw_rect(Rect2(p.x - 8, p.y - 3, 3, 8), Color("#e6b887"))
    draw_rect(Rect2(p.x + 5, p.y - 3, 3, 8), Color("#e6b887"))
    draw_rect(Rect2(p.x - 6, p.y - 16, 12, 12), Color("#e6b887"))
    draw_rect(Rect2(p.x - 7, p.y - 18, 14, 5), Color("#49352d"))
    draw_rect(Rect2(p.x - 6, p.y - 14, 2, 2), Color("#292929"))
    draw_rect(Rect2(p.x + 4, p.y - 14, 2, 2), Color("#292929"))
    draw_rect(Rect2(p.x - 6, p.y - 6, 12, 3), Color("#e4d7b4"))

func draw_ellipse_placeholder(center: Vector2, size: Vector2, color: Color) -> void:
    draw_rect(Rect2(center - size, size * 2.0), color)

func _draw_controls() -> void:
    # joystick semi-transparent
    draw_circle(joystick_origin, JOY_RADIUS, Color(0.05, 0.08, 0.07, 0.34))
    draw_arc(joystick_origin, JOY_RADIUS, 0.0, TAU, 48, Color(0.85, 0.92, 0.82, 0.65), 2.0)
    draw_circle(joystick_origin + joystick_vector * JOY_RADIUS, 17.0, Color(0.88, 0.93, 0.84, 0.72))
    draw_arc(joystick_origin + joystick_vector * JOY_RADIUS, 17.0, 0.0, TAU, 32, Color("#435c48"), 2.0)
    # bouton d'action
    draw_circle(Vector2(425, 210), BUTTON_RADIUS, Color(0.13, 0.24, 0.18, 0.78))
    draw_arc(Vector2(425, 210), BUTTON_RADIUS, 0.0, TAU, 40, Color("#d9e8cf"), 2.0)
    draw_string(ThemeDB.fallback_font, Vector2(397, 214), "AGIR", HORIZONTAL_ALIGNMENT_CENTER, 56, 12, Color.WHITE)

func _draw_message() -> void:
    draw_rect(Rect2(82, 12, 316, 25), Color(0.05, 0.08, 0.06, 0.78))
    draw_string(ThemeDB.fallback_font, Vector2(92, 29), message, HORIZONTAL_ALIGNMENT_LEFT, 296, 12, Color.WHITE)
