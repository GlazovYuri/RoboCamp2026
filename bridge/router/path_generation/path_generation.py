import math
from typing import Optional

from bridge import const
from bridge.auxiliary import aux, fld
from bridge.auxiliary import rbt
from bridge.auxiliary.entity import Entity
from bridge.router.actions.action import ActionDomain


def calc_passthrough_point(
    domain: ActionDomain,
    target: aux.Point,
    *,
    avoid_ball: bool = False,
    ignore_ball: bool = False,
    ignore_robots: dict[const.Color, list[int]] = {}
) -> Optional[aux.Point]:
    """
    Рассчитать ближайшую промежуточную путевую точку
    """

    # write your code here

    return target


def correct_target_pos(
    field: fld.Field,
    robot: rbt.Robot,
    target: aux.Point,
    target_vel: aux.Point,
    avoid_ball: bool,
) -> tuple[aux.Point, aux.Point]:
    """Correct target position"""
    ball_pos = field.ball.get_pos()
    field_hull = field.big_hull

    ally_hull = field.ally_goal.hull
    enemy_hull = field.enemy_goal.hull

    # тут можно изменять финальную точку, если она за полем или внутри препятстви

    return target, target_vel


def avoid_goal_zone(field: fld.Field, robot: rbt.Robot, next_point: aux.Point) -> Optional[aux.Point]:
    ally_hull = field.ally_goal.hull
    ally_big_hull = field.ally_goal.big_hull

    enemy_hull = field.enemy_goal.hull
    enemy_big_hull = field.enemy_goal.big_hull

    # тут можно избегать вратарские зоны играющими роботами

    return None
