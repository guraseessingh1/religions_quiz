import pgzrun

TITLE = "Religions Quiz"
WIDTH = 870
HEIGHT = 650

marquee_box = Rect(0, 0, 880, 80)
question_box = Rect(20, 100, 650, 150)
timer_box = Rect(700, 100, 150, 150)
answer_box1 = Rect(20, 270, 300, 150)
answer_box2 = Rect(370, 270, 300, 150)
answer_box3 = Rect(20, 450, 300, 150)
answer_box4 = Rect(370, 450, 300, 150)
skip_box = Rect(700, 270, 150, 330)
next_button_box = Rect(300, 500, 250, 80)

answer_boxes = [answer_box1, answer_box2, answer_box3, answer_box4]

sections = [
    ("Islam", "religion_questions/islam.txt"),
    ("Christianity", "religion_questions/christianity.txt"),
    ("Hinduism", "religion_questions/hinduism.txt"),
    ("Sikhism", "religion_questions/sikhism.txt")
]
current_section_index = 0
current_religion = ""
section_score = 0
total_score = 0

questions = []
question = []
question_index = 0
question_count = 0
time_left = 10
is_game_over = False
in_section = True
show_section_score = False

def draw():
    screen.clear()
    screen.fill("black")

    if show_section_score:
        draw_section_score()
        return

    if is_game_over:
        draw_game_over()
        return

    # Main quiz drawing
    screen.draw.filled_rect(marquee_box, "black")
    screen.draw.filled_rect(question_box, "navy blue")
    screen.draw.filled_rect(timer_box, "navy blue")
    screen.draw.filled_rect(skip_box, "dark green")
    for ab in answer_boxes:
        screen.draw.filled_rect(ab, "dark orange")

    marquee_msg = f"{current_religion} Quiz - Q: {question_index} of {question_count}"
    screen.draw.textbox(marquee_msg, marquee_box, color="white")
    screen.draw.textbox(str(time_left), timer_box, color="white", shadow=(0.5, 0.5), scolor="dim grey")
    screen.draw.textbox("Skip", skip_box, color="black", angle=-90)
    screen.draw.textbox(question[0].strip(), question_box, color="white", shadow=(0.5, 0.5), scolor="dim grey")

    for i, box in enumerate(answer_boxes):
        screen.draw.textbox(question[i + 1].strip(), box, color="black")


def draw_section_score():
    screen.draw.textbox(f"{current_religion} Section Complete!", Rect(100, 150, 650, 100), color="yellow")
    screen.draw.textbox(f"You got {section_score} out of {question_count} correct!", Rect(100, 270, 650, 100), color="white")
    screen.draw.filled_rect(next_button_box, "green")
    screen.draw.textbox("Next Section", next_button_box, color="black")


def draw_game_over():
    screen.draw.textbox("Quiz Complete!", Rect(100, 150, 650, 100), color="cyan")
    screen.draw.textbox(f"Total Score: {total_score} out of {len(sections) * 5}", Rect(100, 270, 650, 100), color="white")


def update():
    if in_section and not show_section_score and not is_game_over:
        move_marquee()


def move_marquee():
    marquee_box.x -= 2
    if marquee_box.right < 0:
        marquee_box.left = WIDTH


def read_question_file(path):
    global questions, question_count
    with open(path, "r") as f:
        questions = [line.strip() for line in f if line.strip()]
    question_count = len(questions)


def read_next_question():
    global question_index
    question_index += 1
    return questions.pop(0).split(",")


def on_mouse_down(pos):
    global show_section_score, section_score, total_score, in_section, is_game_over

    if show_section_score and next_button_box.collidepoint(pos):
        show_section_score = False
        load_next_section()
        return

    if is_game_over:
        return

    for i, box in enumerate(answer_boxes):
        if box.collidepoint(pos):
            if i + 1 == int(question[5]):
                section_score += 1
                correct_answer()
            else:
                game_over()
            return

    if skip_box.collidepoint(pos):
        skip_question()


def correct_answer():
    global question, time_left
    if questions:
        question = read_next_question()
        time_left = 10
    else:
        end_section()


def skip_question():
    global question, time_left
    if questions:
        question = read_next_question()
        time_left = 10
    else:
        end_section()


def game_over():
    global question, time_left, is_game_over
    question = [f"Wrong answer!\nSection Over!", "-", "-", "-", "-", "5"]
    time_left = 0
    is_game_over = True


def end_section():
    global show_section_score, in_section, total_score
    show_section_score = True
    in_section = False
    total_score += section_score


def update_time_left():
    global time_left
    if not is_game_over and in_section and not show_section_score:
        if time_left > 0:
            time_left -= 1
        else:
            end_section()


def load_next_section():
    global current_section_index, current_religion, section_score, question_index, question, questions, time_left, in_section, is_game_over

    if current_section_index >= len(sections):
        is_game_over = True
        return

    name, file = sections[current_section_index]
    current_religion = name
    section_score = 0
    question_index = 0
    read_question_file(file)
    question = read_next_question()
    time_left = 10
    in_section = True
    is_game_over = False
    current_section_index += 1


load_next_section()
clock.schedule_interval(update_time_left, 1)
pgzrun.go()