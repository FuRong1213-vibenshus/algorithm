"""Løsninger til workshoppen FraktalerOgTurtle_Workshop.ipynb.

Vælg, hvilken opgave der skal tegnes, med variablen `exercise` nederst i filen.

Opgave 1: Fraktaltræ
Opgave 2: Sierpinski-trekanten
Opgave 3: Koch-kurven (Kochs snefnug: tre Koch-kurver i en trekant)
"""

from turtle import *


# ---------------------------------------------------------------------------
# Opgave 1: Fraktaltræ
#
# Navnene tegn_træ, længde og niveau er dem, notebooken beder om.
# ---------------------------------------------------------------------------

def tegn_træ(længde, niveau):
    # DEL 4: stopbetingelse
    if niveau == 0:
        return

    # DEL 5: tegn stammen/grenen
    forward(længde)

    # DEL 6: højre gren
    right(30)
    tegn_træ(længde * 0.7, niveau - 1)

    # DEL 7: venstre gren (30 grader tilbage til midten og 30 grader mere)
    left(60)
    tegn_træ(længde * 0.7, niveau - 1)

    # DEL 8: tilbage til udgangspunktet
    right(30)
    backward(længde)


def draw_tree():
    # DEL 1: indstillinger
    speed("slow")
    penup()
    setpos(0, -200)                 # start lidt nede, så træet kan være der
    pendown()
    left(90)                        # vend skildpadden opad

    # DEL 9: kald funktionen
    tegn_træ(100, 5)


# ---------------------------------------------------------------------------
# Opgave 2: Sierpinski-trekanten
# ---------------------------------------------------------------------------

# DEL 3: midtpunkt mellem to punkter
def midpoint(p1, p2):
    mid_x = (p1[0] + p2[0]) / 2
    mid_y = (p1[1] + p2[1]) / 2
    return (mid_x, mid_y)


# DEL 4: tegn en trekant ud fra tre hjørnepunkter
def draw_triangle(vertices):
    penup()
    goto(vertices[0])
    pendown()
    goto(vertices[1])
    goto(vertices[2])
    goto(vertices[0])               # luk trekanten


# DEL 6 og 7: tegn trekanten, og derefter tre mindre trekanter i hjørnerne
def sierpinski(vertices, depth):
    draw_triangle(vertices)

    if depth > 0:
        # øvre trekant (bruger vertices[0])
        sierpinski([vertices[0],
                    midpoint(vertices[0], vertices[1]),
                    midpoint(vertices[0], vertices[2])],
                   depth - 1)
        # venstre trekant (bruger vertices[1])
        sierpinski([vertices[1],
                    midpoint(vertices[1], vertices[0]),
                    midpoint(vertices[1], vertices[2])],
                   depth - 1)
        # højre trekant (bruger vertices[2])
        sierpinski([vertices[2],
                    midpoint(vertices[2], vertices[0]),
                    midpoint(vertices[2], vertices[1])],
                   depth - 1)


def draw_sierpinski():
    # DEL 8: den komplette kode
    speed("fast")
    vertices = [(-200, -100), (0, 200), (200, -100)]
    sierpinski(vertices, 4)


# ---------------------------------------------------------------------------
# Opgave 3: Koch-kurven
# ---------------------------------------------------------------------------

# DEL 4 og 5: en lige linje ved dybde 0, ellers fire mindre Koch-kurver
def koch(length, depth):
    if depth == 0:                  # stopbetingelse: tegn en lige linje
        forward(length)
        return

    koch(length / 3, depth - 1)     # første tredjedel
    left(60)
    koch(length / 3, depth - 1)     # op ad spidsen
    right(120)
    koch(length / 3, depth - 1)     # ned ad spidsen
    left(60)
    koch(length / 3, depth - 1)     # sidste tredjedel


# DEL 6: tre Koch-kurver i en trekant giver snefnugget
def snowflake(side_len, depth):
    for _ in range(3):
        koch(side_len, depth)
        right(120)


def draw_koch():
    # DEL 1 og 7: indstillinger og den komplette kode
    speed("fast")
    penup()
    setpos(-200, 130)
    pendown()
    snowflake(400, 4)


# ---------------------------------------------------------------------------
# Vælg opgave
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    exercise = 1                    # skift til 2 eller 3

    if exercise == 1:
        draw_tree()
    elif exercise == 2:
        draw_sierpinski()
    elif exercise == 3:
        draw_koch()

    done()                          # hold vinduet åbent
