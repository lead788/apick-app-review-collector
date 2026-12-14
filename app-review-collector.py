#!/usr/bin/env python3
"""앱 리뷰 수집·평점 요약 — 앱스토어 앱의 리뷰를 모아 평점별 건수와 최근 불만 리뷰를 정리합니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
