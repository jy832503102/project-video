from manim import *
import math

BG = "#050A14"
PANEL = "#08162F"
CYAN = "#59C8FF"
BLUE = "#2E72FF"
GREEN = "#72FFAF"
RED = "#FF8B95"
GOLD = "#FFD782"
BROWN = "#6B442D"
DARK_BROWN = "#3A2418"
MUTED = "#A9BDD9"
WHITE = "#EAF3FF"
GRAY = "#A8B0BA"


class TimedScene(Scene):
    time_scale = 1.0

    def play(self, *args, **kwargs):
        kwargs["run_time"] = kwargs.get("run_time", 1) * self.time_scale
        return super().play(*args, **kwargs)

    def wait(self, duration=1, stop_condition=None, frozen_frame=None):
        return super().wait(duration * self.time_scale, stop_condition=stop_condition, frozen_frame=frozen_frame)


def add_grid(scene):
    scene.camera.background_color = BG
    grid = NumberPlane(
        x_range=[-8, 8, 1],
        y_range=[-4.5, 4.5, 1],
        background_line_style={"stroke_color": "#24476F", "stroke_width": 1, "stroke_opacity": 0.20},
        axis_config={"stroke_opacity": 0},
    )
    scene.add(grid)
    return grid


def title_block(eyebrow, title, subtitle=None):
    e = Text(eyebrow.upper(), font_size=22, color=CYAN, weight=MEDIUM)
    t = Text(title, font_size=42, color=WHITE, weight=BOLD)
    t.next_to(e, DOWN, aligned_edge=LEFT, buff=0.16)
    group = VGroup(e, t)
    if subtitle:
        s = Text(subtitle, font_size=20, color=MUTED)
        s.next_to(t, DOWN, aligned_edge=LEFT, buff=0.20)
        group.add(s)
    group.to_corner(UL, buff=0.55)
    return group


def hold_until(scene, target_seconds):
    pre_hold_target = target_seconds - 4
    remaining = pre_hold_target - scene.time
    if remaining > 0:
        Scene.wait(scene, remaining)
    Scene.wait(scene, 4)


def lego_brick(cols=4, rows=2, color=BLUE, scale=1.0, stroke=WHITE):
    w = cols * 0.42 * scale
    h = rows * 0.36 * scale
    body = RoundedRectangle(
        width=w,
        height=h,
        corner_radius=0.06 * scale,
        stroke_color=stroke,
        stroke_width=2.2,
        fill_color=color,
        fill_opacity=0.90,
    )
    highlight = Line(body.get_corner(UL) + RIGHT * 0.10 * scale, body.get_corner(UR) + LEFT * 0.10 * scale,
                     stroke_width=2, color=WHITE).set_opacity(0.25)
    studs = VGroup()
    for r in range(rows):
        for c in range(cols):
            stud = Circle(
                radius=0.075 * scale,
                stroke_color=WHITE,
                stroke_width=1.3,
                fill_color=color,
                fill_opacity=1.0,
            )
            stud.move_to(body.get_center() + LEFT * w / 2 + RIGHT * (c + 0.5) * w / cols +
                         UP * h / 2 + DOWN * (r + 0.45) * h / rows)
            studs.add(stud)
    shadow = body.copy().set_fill("#000000", opacity=0.25).set_stroke(opacity=0).shift(DOWN * 0.06 * scale + RIGHT * 0.05 * scale)
    return VGroup(shadow, body, highlight, studs)


def voxel_eagle(scale=0.22):
    # Simple voxel silhouette inspired by the project model: white head, yellow beak, brown body, green base.
    data = []
    # base
    for x in range(-5, 6):
        data.append((x, -5, "#244F2C"))
    for x in range(-4, 5):
        data.append((x, -6, DARK_BROWN))
    # body
    for y, width in [(-4, 5), (-3, 6), (-2, 7), (-1, 7), (0, 6), (1, 5)]:
        for x in range(-width // 2, width // 2 + 1):
            data.append((x, y, BROWN))
    # wings
    for i in range(5):
        data.append((-4 - i, -1 + i // 2, BROWN))
        data.append((4 + i, -1 + i // 2, BROWN))
        data.append((-5 - i, -2 + i // 2, DARK_BROWN))
        data.append((5 + i, -2 + i // 2, DARK_BROWN))
    # head
    for y, width in [(2, 5), (3, 5), (4, 4), (5, 3)]:
        for x in range(-width // 2, width // 2 + 1):
            data.append((x, y, GRAY))
    data += [(-1, 3, "#0B0E14"), (1, 3, "#0B0E14"), (0, 2, GOLD), (0, 1, GOLD), (-1, 1, GOLD), (1, 1, GOLD)]
    data += [(-1, -7, GOLD), (1, -7, GOLD)]

    voxels = VGroup()
    for x, y, color in data:
        sq = Square(side_length=scale, stroke_color="#15263D", stroke_width=1.0, fill_color=color, fill_opacity=0.95)
        sq.move_to(RIGHT * x * scale + UP * y * scale)
        voxels.add(sq)
    return voxels


def data_arrow(start, end, color=CYAN):
    arrow = Arrow(start, end, buff=0.18, stroke_width=4, color=color, max_tip_length_to_length_ratio=0.12)
    dots = VGroup()
    for i in range(5):
        dot = Dot(point=start + (end - start) * (i + 1) / 6, radius=0.035, color=color).set_opacity(0.75)
        dots.add(dot)
    return VGroup(arrow, dots)


def scanner(width=2.6, height=1.6, color=GREEN):
    rect = RoundedRectangle(width=width, height=height, corner_radius=0.08, stroke_color=color, stroke_width=3)
    sweep = Line(rect.get_left() + UP * height / 2, rect.get_left() + DOWN * height / 2, color=color, stroke_width=5)
    sweep.set_opacity(0.85)
    return VGroup(rect, sweep)


def chip_icon():
    chip = RoundedRectangle(width=2.5, height=1.65, corner_radius=0.12, stroke_color=GREEN, stroke_width=3,
                            fill_color=PANEL, fill_opacity=0.88)
    pins = VGroup()
    for side in [UP, DOWN]:
        for i in range(6):
            p = Line(LEFT * 0.06, RIGHT * 0.06, stroke_width=3, color=GREEN)
            p.move_to(chip.get_center() + side * 0.92 + LEFT * 0.9 + RIGHT * i * 0.36)
            pins.add(p)
    gear = VGroup(Circle(radius=0.32, color=CYAN, stroke_width=3),
                  RegularPolygon(n=8, radius=0.48, color=CYAN, stroke_width=2).set_opacity(0.55))
    queue_dots = VGroup(*[Circle(radius=0.07, fill_color=GOLD, fill_opacity=1, stroke_width=0) for _ in range(5)]).arrange(RIGHT, buff=0.15)
    queue_dots.next_to(gear, DOWN, buff=0.20)
    return VGroup(chip, pins, gear, queue_dots)


def mini_screen():
    screen = RoundedRectangle(width=3.0, height=1.75, corner_radius=0.10, stroke_color=BLUE, stroke_width=3,
                              fill_color="#071326", fill_opacity=0.90)
    eagle = voxel_eagle(scale=0.08).move_to(screen.get_center() + LEFT * 0.70)
    timeline = VGroup()
    for i, color in enumerate([RED, GOLD, GREEN, CYAN]):
        bar = RoundedRectangle(width=0.18 + i * 0.20, height=0.10, corner_radius=0.03,
                               fill_color=color, fill_opacity=0.95, stroke_width=0)
        bar.move_to(screen.get_center() + RIGHT * 0.65 + DOWN * 0.45 + UP * i * 0.27)
        timeline.add(bar)
    return VGroup(screen, eagle, timeline)


def score_meter(score=95):
    arc = Arc(radius=1.0, start_angle=200 * DEGREES, angle=140 * DEGREES, color=GOLD, stroke_width=10)
    ticks = VGroup()
    for i in range(7):
        a = (200 + i * 140 / 6) * DEGREES
        ticks.add(Line(np.array([math.cos(a), math.sin(a), 0]) * 0.78,
                       np.array([math.cos(a), math.sin(a), 0]) * 0.95,
                       color=WHITE, stroke_width=2))
    angle = (200 + 140 * score / 100) * DEGREES
    needle = Line(ORIGIN, np.array([math.cos(angle), math.sin(angle), 0]) * 0.76, color=GREEN, stroke_width=6)
    hub = Dot(ORIGIN, radius=0.08, color=GREEN)
    value = Text(str(score), font_size=46, color=GOLD, weight=BOLD).move_to(DOWN * 0.42)
    label = Text("score", font_size=20, color=MUTED).next_to(value, DOWN, buff=0.05)
    return VGroup(arc, ticks, needle, hub, value, label)


def icon_area():
    grid = VGroup()
    for x in range(3):
        for y in range(2):
            grid.add(Square(side_length=0.22, stroke_color=CYAN, stroke_width=1.5, fill_color=CYAN, fill_opacity=0.25)
                     .shift(RIGHT * x * 0.24 + UP * y * 0.24))
    return grid.center()


def icon_support():
    top = lego_brick(3, 1, GREEN, scale=0.62)
    pillars = VGroup(*[Rectangle(width=0.18, height=0.55, fill_color=GREEN, fill_opacity=0.75, stroke_color=WHITE, stroke_width=1)
                       for _ in range(3)]).arrange(RIGHT, buff=0.25)
    pillars.next_to(top, DOWN, buff=0.06)
    return VGroup(top, pillars).scale(0.75)


def icon_lock():
    a = lego_brick(2, 1, GOLD, scale=0.68)
    b = lego_brick(2, 1, BLUE, scale=0.68).shift(RIGHT * 0.55 + DOWN * 0.28)
    return VGroup(a, b).center()


def icon_interlock():
    a = lego_brick(3, 1, RED, scale=0.62)
    b = lego_brick(3, 1, CYAN, scale=0.62).rotate(90 * DEGREES)
    return VGroup(a, b).center()


class PipelineOverview(TimedScene):
    def construct(self):
        add_grid(self)
        header = title_block("Project Overview", "Model -> planner -> playback", "The build becomes a visual assembly pipeline.")
        self.play(FadeIn(header, shift=DOWN * 0.2), run_time=0.7)

        model = voxel_eagle(scale=0.18).move_to(LEFT * 5.2 + DOWN * 0.25)
        scan = scanner(width=2.4, height=2.8, color=CYAN).move_to(model)
        brick_cloud = VGroup(
            lego_brick(1, 1, RED, 0.62), lego_brick(2, 1, GOLD, 0.62), lego_brick(4, 1, GREEN, 0.62),
            lego_brick(2, 2, BLUE, 0.62), lego_brick(3, 1, CYAN, 0.62), lego_brick(1, 2, RED, 0.62)
        ).arrange_in_grid(rows=2, cols=3, buff=0.25).move_to(LEFT * 1.55 + DOWN * 0.20)
        queue = VGroup(*[lego_brick(2, 1, c, 0.48) for c in [GOLD, GREEN, BLUE, RED, CYAN]]).arrange(RIGHT, buff=0.18)
        rail = Line(LEFT * 1.7, RIGHT * 1.7, color=CYAN, stroke_width=5).next_to(queue, DOWN, buff=0.18)
        queue_group = VGroup(queue, rail).move_to(RIGHT * 2.05 + DOWN * 0.20)
        playback = voxel_eagle(scale=0.16).move_to(RIGHT * 5.45 + DOWN * 0.30)

        labels = VGroup(
            Text("input", font_size=24, color=CYAN).next_to(model, DOWN, buff=0.28),
            Text("packing", font_size=24, color=GREEN).next_to(brick_cloud, DOWN, buff=0.28),
            Text("queue", font_size=24, color=GOLD).next_to(queue_group, DOWN, buff=0.28),
            Text("playback", font_size=24, color=CYAN).next_to(playback, DOWN, buff=0.28),
        )
        arrows = VGroup(data_arrow(model.get_right(), brick_cloud.get_left(), CYAN),
                        data_arrow(brick_cloud.get_right(), queue_group.get_left(), GREEN),
                        data_arrow(queue_group.get_right(), playback.get_left(), CYAN))

        self.play(LaggedStart(*[FadeIn(v, scale=0.65) for v in model], lag_ratio=0.015), run_time=0.9)
        self.play(Create(scan[0]), scan[1].animate.shift(RIGHT * 2.2), run_time=0.85)
        self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.18) for b in brick_cloud], lag_ratio=0.10), Create(arrows[0]), run_time=0.9)
        self.play(LaggedStart(*[b.animate.shift(RIGHT * 0.18) for b in queue], lag_ratio=0.12), Create(arrows[1]), FadeIn(rail), run_time=0.8)
        self.play(LaggedStart(*[FadeIn(v, scale=0.72) for v in playback], lag_ratio=0.01), Create(arrows[2]), FadeIn(labels), run_time=0.9)
        focus = SurroundingRectangle(queue_group, color=GREEN, buff=0.18, stroke_width=5)
        self.play(Create(focus), run_time=0.55)
        self.play(focus.animate.set_stroke(width=9, opacity=0.35), rate_func=there_and_back, run_time=0.75)
        hold_until(self, 15)


class ArchitectureLayers(TimedScene):
    def construct(self):
        add_grid(self)
        header = title_block("Code Architecture", "Three visual layers", "Parser, algorithm engine, and UI renderer.")
        self.play(FadeIn(header, shift=DOWN * 0.2), run_time=0.7)

        parser = voxel_eagle(scale=0.13).move_to(LEFT * 4.25 + UP * 0.85)
        scan = scanner(width=2.0, height=2.0, color=CYAN).move_to(parser)
        engine = chip_icon().scale(1.15).move_to(ORIGIN + DOWN * 0.05)
        ui = mini_screen().scale(1.05).move_to(RIGHT * 4.25 + DOWN * 0.25)
        belt_bricks = VGroup(*[lego_brick(2, 1, c, 0.42) for c in [RED, GOLD, GREEN, BLUE]]).arrange(RIGHT, buff=0.13)
        belt_bricks.next_to(engine, DOWN, buff=0.40)

        flow1 = data_arrow(parser.get_right(), engine.get_left(), CYAN)
        flow2 = data_arrow(engine.get_right(), ui.get_left(), GREEN)
        labels = VGroup(
            Text("parse", font_size=24, color=CYAN).next_to(parser, DOWN, buff=0.25),
            Text("optimize + queue", font_size=24, color=GREEN).next_to(engine, UP, buff=0.20),
            Text("render", font_size=24, color=BLUE).next_to(ui, DOWN, buff=0.25),
        )

        self.play(FadeIn(parser, scale=0.8), Create(scan[0]), run_time=0.75)
        self.play(scan[1].animate.shift(RIGHT * 1.7), run_time=0.65)
        self.play(FadeIn(engine, scale=0.75), Create(flow1), run_time=0.8)
        self.play(Rotate(engine[2][1], angle=PI / 2), LaggedStart(*[FadeIn(b, shift=UP * 0.16) for b in belt_bricks], lag_ratio=0.10), run_time=0.75)
        self.play(FadeIn(ui, scale=0.78), Create(flow2), FadeIn(labels), run_time=0.85)
        halo = Circle(radius=1.55, color=GREEN, stroke_width=6).move_to(engine)
        self.play(Create(halo), run_time=0.55)
        self.play(halo.animate.scale(1.08).set_stroke(opacity=0.25), rate_func=there_and_back, run_time=0.8)
        hold_until(self, 15)


class GreedyPackingAbstract(TimedScene):
    def construct(self):
        add_grid(self)
        header = title_block("Core Algorithm 1", "Greedy packing", "Scan candidate bricks, then place the strongest one.")
        self.play(FadeIn(header, shift=DOWN * 0.2), run_time=0.7)

        board = NumberPlane(
            x_range=[0, 9, 1], y_range=[0, 6, 1],
            background_line_style={"stroke_color": "#5D7EA8", "stroke_width": 1.4, "stroke_opacity": 0.45},
            axis_config={"stroke_opacity": 0},
        ).scale(0.63).move_to(LEFT * 1.75 + DOWN * 0.45)
        voxels = VGroup()
        for x, y in [(1,1),(2,1),(3,1),(4,1),(5,1),(1,2),(2,2),(3,2),(4,2),(5,2),(2,3),(3,3),(6,3),(6,4),(7,4),(7,5)]:
            sq = Square(side_length=0.58, fill_color="#1F385A", fill_opacity=0.55, stroke_color=CYAN, stroke_width=1)
            sq.move_to(board.c2p(x + 0.5, y + 0.5))
            voxels.add(sq)
        self.play(Create(board), LaggedStart(*[FadeIn(v) for v in voxels], lag_ratio=0.02), run_time=0.9)

        candidates = [
            (1, 1, 1, 1, RED, 30),
            (1, 1, 2, 1, GOLD, 62),
            (2, 1, 2, 2, BLUE, 78),
            (1, 1, 4, 2, GREEN, 95),
            (6, 4, 2, 2, CYAN, 72),
        ]
        meter = score_meter(0).scale(0.92).move_to(RIGHT * 4.2 + DOWN * 0.20)
        self.play(FadeIn(meter, scale=0.75), run_time=0.45)
        best_visual = None
        best_outline = None
        for x, y, w, h, color, score in candidates:
            probe = RoundedRectangle(width=w * 0.63, height=h * 0.63, corner_radius=0.04,
                                     stroke_color=color, stroke_width=5, fill_color=color, fill_opacity=0.18)
            probe.move_to(board.c2p(x + w / 2, y + h / 2))
            candidate_brick = lego_brick(w, h, color, scale=0.70).move_to(probe)
            new_meter = score_meter(score).scale(0.92).move_to(meter)
            self.play(FadeIn(probe), Transform(meter, new_meter), run_time=0.42)
            self.play(FadeIn(candidate_brick, scale=0.88), run_time=0.20)
            if score == 95:
                best_visual = candidate_brick
                best_outline = probe
            else:
                self.play(FadeOut(candidate_brick), FadeOut(probe), run_time=0.18)
        glow = SurroundingRectangle(best_outline, color=GREEN, buff=0.08, stroke_width=7)
        label = Text("place first", font_size=34, color=GREEN, weight=BOLD).to_edge(DOWN, buff=0.55)
        self.play(Transform(meter, score_meter(95).scale(0.92).move_to(meter)), Create(glow), FadeIn(label, shift=UP * 0.15), run_time=0.65)
        self.play(best_visual.animate.set_opacity(1), glow.animate.set_stroke(width=10, opacity=0.4), rate_func=there_and_back, run_time=0.75)
        hold_until(self, 17)


class ScoringFunctionAbstract(TimedScene):
    def construct(self):
        add_grid(self)
        header = title_block("Core Algorithm 2", "Scoring function", "Four visual factors feed one score.")
        self.play(FadeIn(header, shift=DOWN * 0.2), run_time=0.7)

        center_brick = lego_brick(4, 2, BLUE, scale=1.18).move_to(LEFT * 0.15 + DOWN * 0.05)
        meter = score_meter(95).scale(0.82).move_to(RIGHT * 4.65 + DOWN * 0.15)
        icons = VGroup(
            icon_area().scale(1.25).move_to(LEFT * 4.45 + UP * 1.65),
            icon_support().scale(1.10).move_to(LEFT * 4.45 + DOWN * 1.30),
            icon_lock().scale(1.10).move_to(RIGHT * 2.45 + UP * 1.65),
            icon_interlock().scale(1.08).move_to(RIGHT * 2.45 + DOWN * 1.30),
        )
        colors = [CYAN, GREEN, GOLD, RED]
        names = ["area", "support", "lock", "interlock"]
        labels = VGroup(*[Text(names[i], font_size=22, color=colors[i]).next_to(icons[i], DOWN, buff=0.16) for i in range(4)])
        beams = VGroup(*[Line(icons[i].get_center(), center_brick.get_center(), color=colors[i], stroke_width=4).set_opacity(0.0) for i in range(4)])
        score_arrow = data_arrow(center_brick.get_right(), meter.get_left(), GREEN)

        self.play(FadeIn(center_brick, scale=0.78), run_time=0.65)
        for i in range(4):
            self.play(FadeIn(icons[i], scale=0.7), FadeIn(labels[i]), run_time=0.35)
            self.play(beams[i].animate.set_opacity(0.75), run_time=0.20)
        self.play(Create(score_arrow), FadeIn(meter, scale=0.75), run_time=0.75)
        formula = Text("weighted factors -> score", font_size=28, color=GOLD, weight=BOLD).to_edge(DOWN, buff=0.55)
        self.play(FadeIn(formula, shift=UP * 0.16), run_time=0.45)
        self.play(Rotate(meter[2], angle=10 * DEGREES, about_point=meter[3].get_center()), rate_func=there_and_back, run_time=0.75)
        hold_until(self, 18)


class MetricsComparisonChart(TimedScene):
    def construct(self):
        add_grid(self)
        header = title_block("Comparison With Metrics", "Before vs after", "The chart shows stability and speed gains.")
        self.play(FadeIn(header, shift=DOWN * 0.2), run_time=0.7)

        stopwatch = VGroup(Circle(radius=0.55, color=CYAN, stroke_width=4),
                           Line(ORIGIN, UP * 0.35, color=CYAN, stroke_width=4),
                           Line(ORIGIN, RIGHT * 0.25, color=CYAN, stroke_width=4)).move_to(LEFT * 5.3 + UP * 0.85)
        jitter_icon = VGroup(*[Line(LEFT * 0.25, RIGHT * 0.25, color=RED, stroke_width=4).rotate(a) for a in [0, 35 * DEGREES, -35 * DEGREES]])
        jitter_icon.move_to(LEFT * 5.3 + DOWN * 1.25)
        metrics = [
            ("40s", "20s", "-50%", stopwatch, UP * 0.85, 1.0, 0.5),
            ("962", "0", "-100%", jitter_icon, DOWN * 1.25, 1.0, 0.02),
        ]
        chart_group = VGroup()
        for v1, v2, improve, icon, pos, w1, w2 in metrics:
            self.play(FadeIn(icon, scale=0.75), run_time=0.30)
            v1_bar = RoundedRectangle(width=0.05, height=0.42, corner_radius=0.08, fill_color=RED, fill_opacity=0.90, stroke_width=0)
            v2_bar = RoundedRectangle(width=0.05, height=0.42, corner_radius=0.08, fill_color=GREEN, fill_opacity=0.90, stroke_width=0)
            v1_bar.move_to(LEFT * 2.25 + pos + UP * 0.25, aligned_edge=LEFT)
            v2_bar.move_to(LEFT * 2.25 + pos + DOWN * 0.25, aligned_edge=LEFT)
            v1_text = Text(v1, font_size=30, color=RED).next_to(v1_bar, RIGHT, buff=0.18)
            v2_text = Text(v2, font_size=30, color=GREEN).next_to(v2_bar, RIGHT, buff=0.18)
            gain = Text(improve, font_size=42, color=GOLD, weight=BOLD).move_to(RIGHT * 4.4 + pos)
            self.play(v1_bar.animate.stretch_to_fit_width(5.0 * w1, about_edge=LEFT), run_time=0.75)
            v1_text.next_to(v1_bar, RIGHT, buff=0.18)
            self.play(FadeIn(v1_text), v2_bar.animate.stretch_to_fit_width(max(0.08, 5.0 * w2), about_edge=LEFT), run_time=0.75)
            v2_text.next_to(v2_bar, RIGHT, buff=0.18)
            self.play(FadeIn(v2_text), FadeIn(gain, scale=0.8), run_time=0.35)
            chart_group.add(icon, v1_bar, v2_bar, v1_text, v2_text, gain)

        self.wait(1.0)
        self.play(FadeOut(chart_group), run_time=0.55)
        final = VGroup(
            lego_brick(4, 2, GREEN, scale=1.0),
            Text("20s", font_size=42, color=GREEN, weight=BOLD),
            Text("0 jitter", font_size=42, color=GREEN, weight=BOLD),
            Text("3-part teaching flow", font_size=36, color=CYAN, weight=BOLD),
        ).arrange(DOWN, buff=0.30).move_to(DOWN * 0.15)
        self.play(LaggedStart(*[FadeIn(x, shift=UP * 0.12) for x in final], lag_ratio=0.12), run_time=0.9)
        hold_until(self, 33)


def stability_icon():
    base = Line(LEFT * 0.95, RIGHT * 0.95, color=GREEN, stroke_width=6)
    brick = lego_brick(4, 1, GREEN, scale=0.72).next_to(base, UP, buff=0.10)
    check = VGroup(
        Line(LEFT * 0.20 + DOWN * 0.05, LEFT * 0.02 + DOWN * 0.22, color=GREEN, stroke_width=7),
        Line(LEFT * 0.02 + DOWN * 0.22, RIGHT * 0.32 + UP * 0.26, color=GREEN, stroke_width=7),
    ).move_to(brick.get_center() + RIGHT * 0.95 + UP * 0.25)
    return VGroup(base, brick, check)


def teaching_flow_icon():
    parts = VGroup(
        lego_brick(2, 1, GOLD, scale=0.60),
        lego_brick(3, 1, GREEN, scale=0.60),
        lego_brick(2, 2, BLUE, scale=0.60),
    ).arrange(RIGHT, buff=0.38)
    arrows = VGroup()
    for i in range(2):
        arrows.add(Arrow(parts[i].get_right(), parts[i + 1].get_left(), buff=0.12, color=CYAN, stroke_width=4))
    return VGroup(parts, arrows)


def complexity_icon():
    chip = chip_icon().scale(0.78)
    gears = VGroup(
        RegularPolygon(n=8, radius=0.26, color=GOLD, stroke_width=3).move_to(chip.get_center() + LEFT * 0.52 + UP * 0.10),
        RegularPolygon(n=8, radius=0.20, color=RED, stroke_width=3).move_to(chip.get_center() + RIGHT * 0.42 + DOWN * 0.12),
    )
    return VGroup(chip, gears)


class ResultsReflectionAbstract(TimedScene):
    def construct(self):
        add_grid(self)
        header = title_block(
            "Results & Reflection",
            "Stable, explainable, teachable",
        )
        self.play(FadeIn(header, shift=DOWN * 0.2), run_time=0.7)

        # Start with a noisy black-box rebuild, then transform it into a readable assembly lane.
        blackbox = RoundedRectangle(
            width=2.55,
            height=2.0,
            corner_radius=0.16,
            stroke_color=RED,
            stroke_width=3,
            fill_color="#120A14",
            fill_opacity=0.86,
        ).move_to(LEFT * 4.65 + DOWN * 0.25)
        noisy = VGroup()
        for i, color in enumerate([RED, GOLD, CYAN, RED, BLUE, GREEN, RED]):
            b = lego_brick(1 + (i % 2), 1, color, scale=0.42)
            b.rotate(((i % 3) - 1) * 18 * DEGREES)
            b.move_to(blackbox.get_center() + LEFT * 0.80 + RIGHT * (i % 3) * 0.55 + UP * (0.55 - (i // 3) * 0.58))
            noisy.add(b)
        jitter_marks = VGroup(*[
            Line(LEFT * 0.12, RIGHT * 0.12, color=RED, stroke_width=3).rotate(a).move_to(blackbox.get_center() + RIGHT * 1.05 + UP * 0.55)
            for a in [0, 45 * DEGREES, -45 * DEGREES]
        ])
        black_label = Text("V1", font_size=28, color=RED, weight=BOLD).next_to(blackbox, DOWN, buff=0.18)
        self.play(FadeIn(blackbox), LaggedStart(*[FadeIn(x, scale=0.8) for x in noisy], lag_ratio=0.06), FadeIn(jitter_marks), FadeIn(black_label), run_time=0.95)
        self.play(noisy.animate.shift(RIGHT * 0.08), rate_func=there_and_back, run_time=0.45)

        lane = RoundedRectangle(
            width=5.45,
            height=1.34,
            corner_radius=0.18,
            stroke_color=GREEN,
            stroke_width=4,
            fill_color=PANEL,
            fill_opacity=0.74,
        ).move_to(ORIGIN + DOWN * 0.25)
        rail = Line(lane.get_left() + RIGHT * 0.35, lane.get_right() + LEFT * 0.35, color=CYAN, stroke_width=5)
        ordered = VGroup(*[lego_brick(2, 1, c, scale=0.52) for c in [GOLD, GREEN, BLUE, CYAN, RED]]).arrange(RIGHT, buff=0.28)
        ordered.move_to(lane.get_center() + UP * 0.05)
        lane_label = Text("V2 ordered flow", font_size=26, color=GREEN, weight=BOLD).next_to(lane, DOWN, buff=0.18)
        flow_arrow = data_arrow(blackbox.get_right(), lane.get_left(), GREEN)
        self.play(Create(flow_arrow), FadeIn(lane), Create(rail), run_time=0.75)
        self.play(LaggedStart(*[FadeIn(b, shift=UP * 0.14) for b in ordered], lag_ratio=0.12), FadeIn(lane_label), run_time=0.85)
        self.play(FadeOut(jitter_marks), blackbox.animate.set_stroke(color=MUTED, opacity=0.35), noisy.animate.set_opacity(0.28), run_time=0.55)

        screen = mini_screen().scale(1.28).move_to(RIGHT * 4.75 + DOWN * 0.10)
        learner = VGroup(
            Circle(radius=0.34, color=CYAN, stroke_width=3),
            Line(DOWN * 0.35, DOWN * 1.05, color=CYAN, stroke_width=4),
            Line(DOWN * 0.62, LEFT * 0.42 + DOWN * 0.82, color=CYAN, stroke_width=4),
            Line(DOWN * 0.62, RIGHT * 0.42 + DOWN * 0.82, color=CYAN, stroke_width=4),
        ).scale(0.62).next_to(screen, RIGHT, buff=0.35)
        screen_label = Text("learning flow", font_size=26, color=CYAN, weight=BOLD).next_to(screen, DOWN, buff=0.18)
        self.play(Create(data_arrow(lane.get_right(), screen.get_left(), CYAN)), FadeIn(screen, scale=0.8), FadeIn(learner), FadeIn(screen_label), run_time=0.9)

        # Summarize the reflection with three visual result cards.
        summary_icons = VGroup(
            stability_icon(),
            teaching_flow_icon(),
            complexity_icon(),
        )
        summary_titles = VGroup(
            Text("stable", font_size=28, color=GREEN, weight=BOLD),
            Text("explainable", font_size=28, color=CYAN, weight=BOLD),
            Text("trade-off", font_size=28, color=GOLD, weight=BOLD),
        )
        cards = VGroup()
        for icon, title, color in zip(summary_icons, summary_titles, [GREEN, CYAN, GOLD]):
            panel = RoundedRectangle(
                width=3.1,
                height=2.2,
                corner_radius=0.16,
                stroke_color=color,
                stroke_width=3,
                fill_color=PANEL,
                fill_opacity=0.82,
            )
            icon.scale(0.72).move_to(panel.get_center() + UP * 0.26)
            title.next_to(icon, DOWN, buff=0.22)
            cards.add(VGroup(panel, icon, title))
        cards.arrange(RIGHT, buff=0.48).move_to(DOWN * 0.30)

        self.play(
            FadeOut(blackbox),
            FadeOut(noisy),
            FadeOut(black_label),
            FadeOut(flow_arrow),
            FadeOut(lane),
            FadeOut(rail),
            FadeOut(ordered),
            FadeOut(lane_label),
            FadeOut(screen),
            FadeOut(learner),
            FadeOut(screen_label),
            run_time=0.65,
        )
        self.play(LaggedStart(*[FadeIn(card, shift=UP * 0.15) for card in cards], lag_ratio=0.16), run_time=1.0)
        next_note = Text("next: more models + broader benchmarks", font_size=30, color=WHITE)
        next_note.to_edge(DOWN, buff=0.72)
        self.play(FadeIn(next_note, shift=UP * 0.12), run_time=0.45)
        self.play(cards.animate.scale(1.02), rate_func=there_and_back, run_time=0.70)
        hold_until(self, 30)


def warning_burst(center, color=RED, radius=0.38):
    burst = VGroup()
    for angle in range(0, 360, 45):
        direction = np.array([math.cos(angle * DEGREES), math.sin(angle * DEGREES), 0])
        burst.add(Line(center + direction * radius * 0.42, center + direction * radius, color=color, stroke_width=4))
    return burst


def ghost_brick(cols=4, rows=2, color=CYAN, scale=1.0):
    ghost = lego_brick(cols, rows, color, scale=scale)
    ghost.set_opacity(0.18)
    ghost.set_stroke(color=color, opacity=0.45)
    return ghost


class V1JitterProblemAbstract(TimedScene):
    def construct(self):
        add_grid(self)
        header = title_block("Version 1 Problem", "Jitter from repeated retries", "Blocked bricks keep trying the same target.")

        lane = RoundedRectangle(
            width=8.0,
            height=4.7,
            corner_radius=0.22,
            stroke_color="#1E4069",
            stroke_width=3,
            fill_color=PANEL,
            fill_opacity=0.42,
        ).move_to(DOWN * 0.28)
        target = RoundedRectangle(
            width=2.45,
            height=1.05,
            corner_radius=0.08,
            stroke_color=CYAN,
            stroke_width=4,
            fill_color=CYAN,
            fill_opacity=0.05,
        ).move_to(DOWN * 0.55)
        target_dash = DashedVMobject(target.copy(), num_dashes=30).set_stroke(CYAN, width=4, opacity=0.85)
        target_label = Text("target slot", font_size=24, color=CYAN).next_to(target_dash, DOWN, buff=0.25)

        jitter_anchor = target.get_center() + UP * 0.78
        occupied = lego_brick(4, 2, DARK_BROWN, scale=1.25).move_to(target.get_center() + DOWN * 0.08)
        incoming = lego_brick(4, 2, GOLD, scale=1.18).move_to(target.get_center() + UP * 1.62)
        ghost_top = ghost_brick(4, 2, GOLD, scale=1.18).move_to(jitter_anchor + UP * 0.35)
        ghost_bottom = ghost_brick(4, 2, GOLD, scale=1.18).move_to(jitter_anchor + DOWN * 0.35)
        shake_arrow = DoubleArrow(
            jitter_anchor + RIGHT * 1.95 + UP * 0.42,
            jitter_anchor + RIGHT * 1.95 + DOWN * 0.42,
            color=RED,
            stroke_width=5,
            buff=0.05,
            max_tip_length_to_length_ratio=0.22,
        )
        blocked = VGroup(
            Circle(radius=0.36, color=RED, stroke_width=5),
            Line(LEFT * 0.23 + DOWN * 0.23, RIGHT * 0.23 + UP * 0.23, color=RED, stroke_width=5),
            Line(LEFT * 0.23 + UP * 0.23, RIGHT * 0.23 + DOWN * 0.23, color=RED, stroke_width=5),
        ).move_to(target.get_center() + RIGHT * 1.75 + UP * 0.06)

        retry_arcs = VGroup()
        for i in range(4):
            arc = ArcBetweenPoints(
                incoming.get_center() + LEFT * (2.35 + i * 0.14) + UP * 0.12,
                target.get_center() + LEFT * 1.30 + UP * (0.25 - i * 0.08),
                angle=-1.0,
                color=RED,
                stroke_width=4,
            ).set_opacity(0.36 + i * 0.14)
            retry_arcs.add(arc)

        self.add(lane, target_dash, target_label)
        self.play(FadeIn(header, shift=DOWN * 0.2), FadeIn(occupied, scale=0.82), run_time=0.7)
        self.play(FadeIn(incoming, shift=DOWN * 0.2), run_time=0.55)
        self.play(Create(retry_arcs[0]), incoming.animate.move_to(jitter_anchor), run_time=0.75)
        self.play(FadeIn(blocked, scale=0.7), FadeIn(warning_burst(blocked.get_center(), RED)), run_time=0.35)

        traces = VGroup()
        for i, offset in enumerate([UP * 0.32, DOWN * 0.32, UP * 0.26, DOWN * 0.25, UP * 0.20, DOWN * 0.18]):
            trace = incoming.copy().set_opacity(0.12 + 0.02 * i).set_stroke(RED, opacity=0.25)
            trace.shift(offset)
            traces.add(trace)
        self.play(FadeIn(ghost_top), FadeIn(ghost_bottom), FadeIn(shake_arrow), run_time=0.45)
        for i in range(6):
            direction = UP if i % 2 == 0 else DOWN
            self.play(
                incoming.animate.shift(direction * 0.34),
                Create(retry_arcs[min(i // 2 + 1, 3)]),
                rate_func=there_and_back,
                run_time=0.38,
            )
        self.play(FadeIn(traces), run_time=0.45)

        counter_panel = RoundedRectangle(
            width=3.2,
            height=1.05,
            corner_radius=0.12,
            stroke_color=RED,
            stroke_width=3,
            fill_color="#160A12",
            fill_opacity=0.86,
        ).to_corner(DR, buff=0.72).shift(UP * 0.38)
        counter = VGroup(
            Text("retry loop", font_size=24, color=RED, weight=BOLD),
            Text("conflict -> retry -> conflict", font_size=18, color=MUTED),
        ).arrange(DOWN, buff=0.12).move_to(counter_panel)
        self.play(FadeIn(counter_panel), FadeIn(counter, shift=UP * 0.12), run_time=0.5)
        self.play(
            incoming.animate.shift(UP * 0.22),
            blocked.animate.scale(1.10),
            shake_arrow.animate.set_stroke(width=8, opacity=0.65),
            rate_func=there_and_back,
            run_time=0.8,
        )
        hold_until(self, 26)


class V1TiltedProblemAbstract(TimedScene):
    def construct(self):
        add_grid(self)
        header = title_block("Version 1 Problem", "Tilted initial orientation", "Disassembled bricks can start at unstable angles.")

        floor = Line(LEFT * 5.1, RIGHT * 5.2, color=CYAN, stroke_width=5).shift(DOWN * 1.75)
        floor_glow = floor.copy().set_stroke(CYAN, width=12, opacity=0.16)
        horizon = DashedLine(LEFT * 5.1, RIGHT * 5.2, color="#22466F", stroke_width=2).shift(DOWN * 0.65)
        ideal = ghost_brick(4, 2, GREEN, scale=1.22).move_to(DOWN * 1.19)
        ideal.set_opacity(0.22)
        ideal_label = Text("expected flat pose", font_size=24, color=GREEN).next_to(ideal, DOWN, buff=0.26)

        falling = lego_brick(4, 2, GOLD, scale=1.2).rotate(36 * DEGREES).move_to(LEFT * 3.9 + UP * 1.65)
        path = ArcBetweenPoints(
            falling.get_center() + RIGHT * 0.20,
            RIGHT * 0.85 + DOWN * 1.05,
            angle=-0.78,
            color=RED,
            stroke_width=5,
        )
        arrow_tip = Arrow(
            path.point_from_proportion(0.70),
            path.point_from_proportion(0.86),
            buff=0,
            color=RED,
            stroke_width=5,
            max_tip_length_to_length_ratio=0.28,
        )

        tilted_final = lego_brick(4, 2, GOLD, scale=1.2).rotate(36 * DEGREES).move_to(RIGHT * 1.0 + DOWN * 1.02)
        contact = Dot(tilted_final.get_center() + DOWN * 0.58 + LEFT * 0.32, radius=0.07, color=RED)
        angle_arc = Arc(
            radius=0.70,
            start_angle=0,
            angle=36 * DEGREES,
            color=RED,
            stroke_width=5,
        ).move_arc_center_to(contact.get_center())
        angle_label = Text("unstable angle", font_size=24, color=RED, weight=BOLD).move_to(RIGHT * 4.1 + DOWN * 0.72)
        angle_pointer = Line(angle_arc.get_right(), angle_label.get_left(), color=RED, stroke_width=3).set_opacity(0.70)

        self.add(floor_glow, floor, horizon, ideal, ideal_label)
        self.play(FadeIn(header, shift=DOWN * 0.2), run_time=0.7)
        self.play(FadeIn(falling, shift=DOWN * 0.2), run_time=0.55)
        self.play(Create(path), FadeIn(arrow_tip), run_time=0.65)
        self.play(
            falling.animate.move_to(tilted_final.get_center()).rotate(4 * DEGREES),
            rate_func=smooth,
            run_time=1.0,
        )
        self.play(Transform(falling, tilted_final), run_time=0.25)

        impact = warning_burst(contact.get_center(), RED, radius=0.45)
        shadow = Ellipse(width=2.5, height=0.28, fill_color="#000000", fill_opacity=0.38, stroke_width=0)
        shadow.move_to(contact.get_center() + RIGHT * 0.35 + DOWN * 0.05)
        self.play(FadeIn(shadow), FadeIn(contact), Create(impact), run_time=0.35)
        self.play(falling.animate.rotate(-5 * DEGREES), rate_func=there_and_back, run_time=0.55)
        self.play(Create(angle_arc), Create(angle_pointer), FadeIn(angle_label, shift=LEFT * 0.12), run_time=0.55)

        flat_compare = lego_brick(4, 2, GREEN, scale=0.72).move_to(LEFT * 4.85 + DOWN * 1.30)
        tilted_compare = lego_brick(4, 2, RED, scale=0.72).rotate(34 * DEGREES).next_to(flat_compare, UP, buff=0.52)
        compare_arrow = Arrow(
            tilted_compare.get_bottom() + RIGHT * 0.42,
            flat_compare.get_top() + RIGHT * 0.38,
            color=RED,
            stroke_width=4,
            max_tip_length_to_length_ratio=0.16,
        )
        compare_label = Text("pose not normalized", font_size=22, color=RED, weight=BOLD).next_to(tilted_compare, RIGHT, buff=0.30)
        self.play(FadeIn(tilted_compare), FadeIn(flat_compare), Create(compare_arrow), FadeIn(compare_label), run_time=0.75)

        read_panel = RoundedRectangle(
            width=3.45,
            height=1.05,
            corner_radius=0.12,
            stroke_color=RED,
            stroke_width=3,
            fill_color="#160A12",
            fill_opacity=0.86,
        ).to_corner(DR, buff=0.72).shift(UP * 0.38)
        read_text = VGroup(
            Text("hard to read", font_size=25, color=RED, weight=BOLD),
            Text("tilted pieces break visual clarity", font_size=18, color=MUTED),
        ).arrange(DOWN, buff=0.12).move_to(read_panel)
        self.play(FadeIn(read_panel), FadeIn(read_text, shift=UP * 0.12), run_time=0.5)
        self.play(
            falling.animate.rotate(4 * DEGREES),
            angle_arc.animate.set_stroke(width=8, opacity=0.7),
            rate_func=there_and_back,
            run_time=0.8,
        )
        hold_until(self, 25)
