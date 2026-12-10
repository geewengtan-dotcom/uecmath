# -*- coding: utf-8 -*-
"""2025 吉隆坡中华 预考：题目构造函数"""
import json
import os


def _sol(sol):
    return [{"label": a, "labelEn": b, "text": c, "textEn": d} for a, b, c, d in sol]


def mcq(no, page, topic, topicZh, topicEn, en, zh, options, answer, hint, hintEn, sol,
        status="checked", issue=None, issueEn=None, figure=None, alt=None):
    q = {
        "no": no, "page": page, "topic": topic, "topicZh": topicZh, "topicEn": topicEn,
        "en": en, "zh": zh, "options": options, "answer": answer, "status": status,
        "hint": hint, "hintEn": hintEn, "solution": _sol(sol),
    }
    if issue:
        q["issue"] = issue
        q["issueEn"] = issueEn
    if figure:
        q["figure"] = figure
    if alt:
        q["alt"] = alt
    return q


def p2(no, label, page, section, marks, topic, topicZh, topicEn, en, zh, hint, hintEn, sol,
       parts=None, figure=None, issue=None, issueEn=None, status="checked", table=None, alt=None):
    q = {
        "no": no, "label": label, "page": page, "section": section, "marks": marks,
        "topic": topic, "topicZh": topicZh, "topicEn": topicEn,
        "en": en, "zh": zh, "status": status,
        "hint": hint, "hintEn": hintEn, "solution": _sol(sol),
    }
    if parts:
        q["parts"] = [dict(p) for p in parts]
    if figure:
        q["figure"] = figure
    if issue:
        q["issue"] = issue
        q["issueEn"] = issueEn
    if table:
        q["table"] = table
    if alt:
        q["alt"] = alt
    return q


def dump(path, qs):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(qs, f, ensure_ascii=False, indent=1)
    print("wrote", path, len(qs))