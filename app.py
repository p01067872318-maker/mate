# -*- coding: utf-8 -*-
"""mate — 대화와 캡처로 일정·학업을 관리하는 AI 비서

실행:  streamlit run app.py
"""
import base64
import calendar as pycal
import hashlib
import html
import io
import json
import random
import re
import time as _clock
import uuid
from datetime import date, datetime, timedelta, timezone

import requests
import streamlit as st

LOGO_B64 = "iVBORw0KGgoAAAANSUhEUgAAALAAAACwCAMAAACYaRRsAAAAkFBMVEXT1/mcpOgaI3P09fwrNolXXp+7w/v5+v5RYNb09f45Rqedl7X+0nHWt5Kxsf95f/t6h/Gdp/h9grCjq/RicenWsXLuxoYAAP8ff/9revCCdHqIe4u8oXs9Q3RzaG22wfy+wvphcvn4+P0iK3oAAABYavZecPnq6/z///7T1/t2hfmLmPuut/z8y3UbJHWZpPuARhpiAAAAMHRSTlP0+f8n////Wvme/////wQJyZf/YV3//wEDmf//////dJ3+/v8A/v7+A/7+/v7///4wEfvPAAANiklEQVR42tWdaZujKhOGi8TYSafXWc95d0yAoHT8///uZVMxUZZopm0+zDnXjMHbx6IoCgQ4jpbTSf25/v79/e2txHcv5dvb+/fv6+7OwwVGaeWP1g87KBjPRV2V5V2ZZfVVLYCzAnYPa3v7BGB9+XpXFFxUmBK30MtCaP9fr68YKaR3rfk5rgQUxW49LvMgsBYXCl5hXUlT6P3tQlHjihegZY4Elo8mcRnCLqzEVeX6FvQe1BgxhTwkMgzJ+wC86tOmok18DGkgFcDDkMgwIO+OSVz8yUUis92AyHAtbyE+H9cgi+JaZLjgXe+gJBQvo5CSK5HHgSUv5FJeuhhiksMFMfR5i5pof4CXUkhV9Imhz1sSTJfEq8yC9YjB5WWGFy+qEMxdYnB5MRnrHuYrdCIxXNsDxQsTuUcMbXAGy7Pfzo7h9HLqAx93tXFnSwSWvmJ3fHGBT8cHsVh9lYikfrBGAcYg1pws0HhdYrH+feqAjztlwHjBhZTWKGD5BtGYsTEKMB7i/v53ekGn15MBPj5URA8p8LKNQksMSmC0dHFNy0NqLA2twIsvRmI4/nVC+EsorKz49xFkEFHd16XR+SSWIQW8Sh98X309/X3qjd+Pf0kbRn/Agq9tjt7ASytlw+s/0OSMyG5speKAm2wC7m4Rw2NE20+l3ZqW77LRofuFlC4oIWS73T5utrRLfKWrjE5wmt0i+noqzs3jY5Zlh8P5fDgcMmKN44ZYQPYd8FCSGV0PvQDVnAa0LZkUmdxmFLLvgO8lmVVb/eqNoj1MtzwSTG6yCFr+F95ntGDJ8di+el/JtliLnH6Ld0DzdVryTWch1CuRU1sdvM2jsGn020N00SKnA79BOR+vAs7ika3IiUYMc7U504Y28byHsxI5US5Swpy9RppRGJETFcYpwHqKJ9DqEtrdbSKnANccgt2itIvHc6LIdwImopAFhYkTzUKJnAhM46xH8RY8RpAks5Ai6656boVpqYGLCK+SahbnFJEhegBKuAaGCDHkJZtDmru4B3AVLbHUeHs+pFoy8XT/tAcciwwaOI8CfkzjXZ3/vb80ZDqqsA/YqYTURmIccsbq2sMhlfg/H6jfjdDBMQE0YcAIbuniMQ0sSHigsTmnEh/OP5/2JCyxF5hUrGCo7d4I0sBs3LE06zxwdkgH3jw9/XMbjGp9iVZiPBnvmoOxicHOw4CWFRJ5DihdYGkVPz9+DnfVLp/PhhujLRqRTWc34Nn0OhIBzF5f7Fc3AEub+LU5Z9fxEI1WuGoArMhW4ksjJqSsO1hVNqt04tX5X09P/8gOWdgPjzsJ3iLUWmStOb+glUFRcVHQKs4mMjOq1voeNPBZA9MQMB2Lb0XLAGpeV4ouauzkBaS4ghXXBW3OMRpvbX5Fpy4en2Wry6QVe6Ibiv2zG2odS8PAdBdnQ2La4EIxUmCTycFzgLpvW88fH3sSSrt5FdaeuEXqAjXzhD5c/YRoc/CbRkZtrGT+a4AD00MQWm9AO5FL0suYYFGECt97mbN+z9YB4wnAnchOh0F7xuJnRtJljEA/9oDJ88cTopMV7kSuGw9J5cgN50V0kczZeYD5vHFdLLU2THEQOCbArWt3tQopWZFUGOw3q0vo89ZRmJa/Pj4UcVjhmDGH7nfbZGPbBaZBo71SWlHbfmV74SNkeULEP8UJCVNe1LwtSkRxa2GANkrqlXR5qhfuFEFPGvjjGftTx5CyKkk7IEKgmFYk9bfNJtsgZ/BCjcCyIDIfsHEPvJilsKYvMhbc8Kqg2JfXjB7mN4HpXLzWU1pisn9qiJ9tq6PTMz+6ZijmLE2sTVqL+PgovWspE4FJXsxbTH9PcMf7hGYEvs2feYsehLc+whoxnScZ2Azq5i1qeWoP+JnMlb2kmN0BWC9IxDIWtrwfaDbg2Q24aIMqgvfPqmv+9bxHdJ6ejjpDvJmLMCMD9fmJWq7vT3EnKEzhTsA20G6inmA8HIl8Bw/h+DZKIz9wie6a79TiTLlYhhYML+lkgTlCU54HzECj0ZbOobBX4L0MGA9omsSRHLGLGL0uAq1U4ubgC4sA5SErxtHAMVNl3qBHz2isVvtxV7uRr2Dje0co9uuRyAw8wT71znZMOXqFyrVJYn9IEWcTkTbsbXIoBGyeaOW1GdP4aTRwKDfBAybcAbPrS7/ZC5A/BoqSLiovQb0W0QCbV46yTmluCe0EgsfIddI5GtirrzZxfxhh3/gKGXM9rKAxFdvQGmAUCIHoVLfW9uyBQNhtUxLu/K3568w+hDVybzCCSHiRjgYOpFpMotIf9/BsdV498na24Lxn2pU1jCYhf86KMDCOAfauFtIqh4bKDH1r3gGo1V+rbOOqbm3G/5ogblk76C+BA+aj25z+HruqUR6A103wfFZLwc4ZbyZp5CsY8Hq2TgFcGXG0wtf6Xjg6UkLdzsHJv69yb6elZguUYaxWrSXB/tuVvnlVdt9w4zq3I/6Ar2gaXUjj3uIZ9eGx7+WanF/m64uZ6H82TZ07xABHdc+dxGq6IPfaNELgewsSl17WGYPrTN1S//SxnuWshUB1iY0WU4Z45rtpQrZq5lRtVYAj9XUVpp5paUIcs2VQaXOzM7s3juFk71l1L4HlFY51axEGQaoLz8BqMkFj5XGv50h43OfqEQG8M/N1kcW7bVyqUz14wDlCjMgQlnd4PkNnSm/JvXKi8ibDdUYszwkmUkYtVRHfYhQVGeONWlAUTqQwb8ImeazMumUMIzHbNIV9YY9KXyWn21Tc63nM4CqzALDXdcnWk56AFQFDChlFYMThneFSwOIW4DqUGZygMA8kmMpa8Gg7ZlyoCVWvwnzimI75BzVmilRSB6FBVKUNcai/1ojw8jaFu7XEGhp5LuV16YZjPokhFEtQ4iP22GhNLmO54dU0MpIsL5d2e4hDKyUNME3yEkwZ40BrVmH4lRfUof9Avcr02Q1DuwDwgMRQajbaBLMXzHWPglWUUHcZD21+Yv4UqQLbIVJ4TWtH0FkibkJZ4o4cXAgdp1N3UKGD6jbIuYrZ8oiumQRjS9Yb2DS3ohU0c/OoeevUjgBtUzMfkjVLmrAchZh/UQE1HXglrCYET3Fr1AwM5ACRMwZqZ7C2vlKvrmPM3A1U/O1Kr+WlpFsv1g5cmf4NR6UdKOpFkBwY4/YxAsweYFkfquwIjnRfccjwGHRf0ShjoEH5gvZB68LZgKf1H4z1ehHOS9KuhaNWHVKV3s9FRvPD+sF1UN0bO0m5WbPcwb0702+aNIsGSVU18srHBudluA+pl6H2v29UL6f3KiOB5Q+ZqZfVjbYmfQBFwcYWbBTdl03tfkzGokd/wlH36vS2ZeZSLhJjiTZsVEmyvDbb76HaO3TXjyfalZm0XY3HmHdZimy0pWkWysytTqNx5rANq96eFT07BcaKUal6kpHuC2ZS8oifDFTPRkP5sUbHnfswdvk/3vuj1sWptpcwJOlbuQd4eKBx40QhU97f2mReFDdPN3pMIjlwDyLDUB95yxR/gsJTZsKZluf2l6SrqBOB0SRgbtaLTQGuEoGnzd1zMhG4YCVN7JonraebbBLjQ7uxBR4TbzdZ4dH8xCiw+ExgNvrB06hJSDcx4XbTgWsf8Nxr6lrgCQUlA09yE5OBGfYAj1g3/0xgPjrNOQo8yU1MtGHmSWKOA4vpwLM7CS9w/XkmMd4x+4DLoYDVLZPcWqCisSyxtOHxf2JjsfXVgCHFhtmU6F2NEMdzWc0NWTcuh1wIJIsQIpdjfTb2NMPAbUWgKxJtRdCviI1HEqQa34BBuwlbA89VdheT/gbrOu9kkzksYBJNxgVEjcrLndqx+vg1503uwuMkJDAKrB9n7VbwdHi6XN5McL/CmlZVpBNxAxWZ+lVFLJDCRL5tc3KpbBXet0Pfy2QAGuPoAet/AD2pTkJrHHRKi+Xj1yD4n+ezaoxJ5H7aJsfSJrA6YKYzDzUmkRuJ61c2ftNyp/eqmmXDOZUb09MGzALbrpKjkqRtI+7JVpcP8DDjjoHqjUKrMJilCnTGTdpJ9QCnetYtDk2mshmEOhnNeWpX+63BzPvDSUShpoJILvDsO+BLXL0x7ryFNln6uXfKU/smw3GN7rDt5X029SNifYTfJyBfZWdRCqcjvBx3aOGbJbsW8aK2QhVfBViorVCPryfAX2J3XFrC6dVs5yu+xna+wmzna3ak/gK80gnrDZO/isRG4HbT78UTq+MBTqd2W3VYPjC026q3JxksmrfeHU/u0QD2LI7ltrhifTr1Dl/gi+6gCe8dvqCNYsn9Hcl3x9PVASI1Wa4BQ3v+m3tEy1L3r+8dNeQegqM/dFyeXfSPRuodM2Q+zVwY9MVRThcHOVULO3hKp31HDnIyxOrktCWZMhHjR2WZw8j4jXtF36m/4L7DyMxxb0VFFiIxlebrP+7NHqi3kNhNfY4ROlDPHllYiC2553A9DlcUEUcWNodCFmhrd4L7FGSVPSriDoU0Ir9IZBGdIp2dlpQK9yXy2E0jskLmdTibPT+sXsyncKMPNnWPjgVR4T9E3Uw/sBuOjnUP52Uc9Crh8aTZ0Dm2zsXNubbtd3vtguX+YWLmdN4bD+d1jj9+/fHj7+2W3L/g7fbvHz9eQ8cf/x+RfL+yZZ8QIQAAAABJRU5ErkJggg=="
LOGO = "data:image/png;base64," + LOGO_B64
try:
    from PIL import Image as _PILImage
    LOGO_IMG = _PILImage.open(io.BytesIO(base64.b64decode(LOGO_B64)))
except Exception:
    LOGO_IMG = "🎓"

st.set_page_config(page_title="mate", page_icon=LOGO_IMG, layout="wide",
                   initial_sidebar_state="collapsed")

# ─────────────────────────────────────────────────────────────
# 기본 상수
# ─────────────────────────────────────────────────────────────
TZ = timezone(timedelta(hours=9))
DAYS = ["월", "화", "수", "목", "금", "토", "일"]
ONLINE = "온라인"
CATS = ["과제", "시험", "팀플", "수업", "학사", "기타"]
CAT_COLOR = {"과제": "#F0567A", "시험": "#7C5CF0", "팀플": "#12A883",
             "수업": "#3D5AFE", "학사": "#8A93A8", "기타": "#E89A1C"}
STATUS = ["시작 전", "진행 중", "완료"]
STAGES = {3: ("3일 전", "과제 시작 알림", "이제 시작하면 여유 있게 끝낼 수 있어요."),
          2: ("2일 전", "진행 상황 확인", "어디까지 했는지 확인해 볼까요?"),
          1: ("1일 전", "최종 검토·제출 준비", "마지막으로 검토하고 제출 준비를 해요."),
          0: ("당일", "제출 여부 확인", "오늘이 마감이에요. 제출했나요?")}
LANGS = {"한국어": "ko", "English": "en", "日本語": "ja", "中文": "zh"}
SCHOOLS = ["세종대학교", "건국대학교", "한양대학교", "경희대학교", "서울시립대학교"]
BLOCK_COLORS = [("#E4E9FF", "#2A3FB8"), ("#FFE3EA", "#B4284C"), ("#DDF5EC", "#0B7257"),
                ("#FFF1C9", "#8A5A00"), ("#ECE5FF", "#5234B8"), ("#DFF1FB", "#125E86"),
                ("#FFE9DC", "#B4501C"), ("#E6F4D9", "#3F7A1F")]

SAMPLE_TIMETABLE = [
    {"강의명": "유통경로관리", "요일": "월", "시작": "10:30", "종료": "12:00", "강의실": "경영관 304"},
    {"강의명": "유통경로관리", "요일": "수", "시작": "10:30", "종료": "12:00", "강의실": "경영관 304"},
    {"강의명": "소비자행동론", "요일": "화", "시작": "13:30", "종료": "15:00", "강의실": "경영관 201"},
    {"강의명": "소비자행동론", "요일": "목", "시작": "13:30", "종료": "15:00", "강의실": "경영관 201"},
    {"강의명": "마케팅조사론", "요일": "월", "시작": "15:00", "종료": "16:30", "강의실": "경영관 412"},
    {"강의명": "마케팅조사론", "요일": "수", "시작": "15:00", "종료": "16:30", "강의실": "경영관 412"},
    {"강의명": "경영통계", "요일": "화", "시작": "09:00", "종료": "10:30", "강의실": "인문관 105"},
    {"강의명": "경영통계", "요일": "목", "시작": "09:00", "종료": "10:30", "강의실": "인문관 105"},
    {"강의명": "비즈니스영어", "요일": "금", "시작": "10:30", "종료": "12:00", "강의실": "어학관 203"},
]

# 전공 용어집: 과목 → [용어(ko/en/ja/zh), 해설(ko/en/ja/zh)]
GLOSSARY = {
    "유통경로관리": [
        {"t": {"ko": "유통경로", "en": "Distribution channel", "ja": "流通チャネル", "zh": "分销渠道"},
         "d": {"ko": "제품이 생산자에서 최종 소비자에게 전달되기까지 거치는 조직들의 연결망.",
               "en": "The network of organizations a product passes through from producer to final consumer.",
               "ja": "製品が生産者から最終消費者に届くまでに経由する組織のつながり。",
               "zh": "产品从生产者到最终消费者所经过的一系列组织。"}},
        {"t": {"ko": "경로 갈등", "en": "Channel conflict", "ja": "チャネル・コンフリクト", "zh": "渠道冲突"},
         "d": {"ko": "경로 구성원끼리 목표나 역할이 어긋나 생기는 마찰. 예: 본사 온라인몰과 대리점의 가격 충돌.",
               "en": "Friction between channel members whose goals or roles clash, e.g. a brand's online store undercutting its dealers.",
               "ja": "チャネル構成員の間で目標や役割が食い違って生じる摩擦。例：本社ECと代理店の価格衝突。",
               "zh": "渠道成员之间因目标或角色不一致而产生的摩擦，例如总部网店与经销商的价格冲突。"}},
        {"t": {"ko": "수직적 마케팅 시스템", "en": "Vertical marketing system (VMS)", "ja": "垂直的マーケティング・システム", "zh": "垂直营销系统"},
         "d": {"ko": "생산자·도매상·소매상이 하나의 체계처럼 통합되어 움직이는 경로 구조.",
               "en": "A channel structure in which producer, wholesaler and retailer act as one unified system.",
               "ja": "生産者・卸売業者・小売業者が一つの体系として統合されて動くチャネル構造。",
               "zh": "生产商、批发商和零售商作为一个统一体系运作的渠道结构。"}},
        {"t": {"ko": "옴니채널", "en": "Omnichannel", "ja": "オムニチャネル", "zh": "全渠道"},
         "d": {"ko": "온·오프라인 채널을 하나로 연결해 고객이 어디서든 같은 경험을 하게 하는 전략.",
               "en": "A strategy that connects online and offline channels so customers get one consistent experience.",
               "ja": "オンラインとオフラインのチャネルをつなぎ、どこでも同じ体験を提供する戦略。",
               "zh": "把线上线下渠道连成一体，让顾客在任何地方都获得一致体验的策略。"}},
    ],
    "소비자행동론": [
        {"t": {"ko": "관여도", "en": "Involvement", "ja": "関与", "zh": "涉入度"},
         "d": {"ko": "소비자가 제품이나 구매 결정에 대해 느끼는 개인적 중요성과 관심의 정도.",
               "en": "How personally important and interesting a product or purchase decision feels to a consumer.",
               "ja": "消費者が製品や購買決定に対して感じる個人的な重要性や関心の度合い。",
               "zh": "消费者对产品或购买决策所感受到的个人重要性和关心程度。"}},
        {"t": {"ko": "인지 부조화", "en": "Cognitive dissonance", "ja": "認知的不協和", "zh": "认知失调"},
         "d": {"ko": "구매 후 자신의 선택이 옳았는지 불안해하는 심리적 불편함.",
               "en": "The psychological discomfort of doubting whether a purchase was the right choice.",
               "ja": "購入後に自分の選択が正しかったか不安になる心理的な不快感。",
               "zh": "购买后怀疑自己的选择是否正确而产生的心理不适。"}},
        {"t": {"ko": "준거집단", "en": "Reference group", "ja": "準拠集団", "zh": "参照群体"},
         "d": {"ko": "개인의 태도와 구매 행동에 기준이 되는 집단.",
               "en": "A group that serves as a standard for a person's attitudes and buying behavior.",
               "ja": "個人の態度や購買行動の基準となる集団。",
               "zh": "作为个人态度和购买行为参照标准的群体。"}},
        {"t": {"ko": "고려상표군", "en": "Consideration set", "ja": "考慮集合", "zh": "考虑集"},
         "d": {"ko": "구매를 결정할 때 실제로 비교 대상에 올리는 브랜드 묶음.",
               "en": "The set of brands a consumer actually compares when deciding what to buy.",
               "ja": "購入を決めるときに実際に比較対象とするブランドの集まり。",
               "zh": "消费者做购买决定时真正拿来比较的品牌集合。"}},
    ],
    "마케팅조사론": [
        {"t": {"ko": "표본추출", "en": "Sampling", "ja": "標本抽出", "zh": "抽样"},
         "d": {"ko": "모집단 전체 대신 일부를 뽑아 조사하는 절차.",
               "en": "Selecting a part of the population to study instead of the whole.",
               "ja": "母集団全体の代わりに一部を選んで調査する手続き。",
               "zh": "从总体中抽取一部分进行调查的程序。"}},
        {"t": {"ko": "타당도", "en": "Validity", "ja": "妥当性", "zh": "效度"},
         "d": {"ko": "측정 도구가 측정하려는 개념을 실제로 측정하는 정도.",
               "en": "The extent to which a measure actually captures the concept it is meant to measure.",
               "ja": "測定用具が測ろうとする概念を実際に測定している程度。",
               "zh": "测量工具真正测到所要测量概念的程度。"}},
        {"t": {"ko": "신뢰도", "en": "Reliability", "ja": "信頼性", "zh": "信度"},
         "d": {"ko": "같은 대상을 반복 측정했을 때 결과가 일관되게 나오는 정도.",
               "en": "How consistent the results are when the same thing is measured repeatedly.",
               "ja": "同じ対象を繰り返し測定したときに結果が一貫している程度。",
               "zh": "对同一对象重复测量时结果保持一致的程度。"}},
        {"t": {"ko": "리커트 척도", "en": "Likert scale", "ja": "リッカート尺度", "zh": "李克特量表"},
         "d": {"ko": "동의하는 정도를 5점·7점 같은 단계로 답하게 하는 척도.",
               "en": "A scale that asks respondents to rate agreement in steps, such as 5 or 7 points.",
               "ja": "同意の度合いを5段階・7段階などで答えてもらう尺度。",
               "zh": "让受访者用5级或7级等来表示同意程度的量表。"}},
    ],
    "경영통계": [
        {"t": {"ko": "귀무가설", "en": "Null hypothesis", "ja": "帰無仮説", "zh": "原假设"},
         "d": {"ko": "차이나 효과가 없다고 가정하는 가설. 검정을 통해 기각 여부를 판단한다.",
               "en": "The hypothesis that there is no difference or effect; a test decides whether to reject it.",
               "ja": "差や効果がないと仮定する仮説。検定によって棄却するかどうかを判断する。",
               "zh": "假定没有差异或效果的假设，通过检验判断是否拒绝。"}},
        {"t": {"ko": "유의확률", "en": "p-value", "ja": "p値", "zh": "p值"},
         "d": {"ko": "귀무가설이 참일 때, 관측된 결과만큼 또는 그보다 극단적인 값이 나올 확률.",
               "en": "The probability of a result at least as extreme as the one observed, if the null hypothesis is true.",
               "ja": "帰無仮説が正しいとき、観測結果と同じかそれ以上に極端な値が出る確率。",
               "zh": "在原假设为真时，得到与观测结果同样或更极端结果的概率。"}},
        {"t": {"ko": "표준편차", "en": "Standard deviation", "ja": "標準偏差", "zh": "标准差"},
         "d": {"ko": "데이터가 평균에서 얼마나 흩어져 있는지를 나타내는 값.",
               "en": "A measure of how spread out the data are around the mean.",
               "ja": "データが平均からどれだけ散らばっているかを示す値。",
               "zh": "表示数据相对于平均值离散程度的数值。"}},
        {"t": {"ko": "회귀분석", "en": "Regression analysis", "ja": "回帰分析", "zh": "回归分析"},
         "d": {"ko": "한 변수가 다른 변수에 미치는 영향을 식으로 추정하는 분석 방법.",
               "en": "A method that estimates, as an equation, how one variable affects another.",
               "ja": "ある変数が別の変数に与える影響を式として推定する分析手法。",
               "zh": "用方程估计一个变量对另一个变量影响的分析方法。"}},
    ],
}

IDEAS = {
    "유통경로관리": ["본사 온라인몰과 대리점 사이의 가격 갈등 사례와 해결 방식 비교",
                 "편의점 퀵커머스가 기존 유통경로에 준 변화",
                 "D2C 브랜드가 오프라인 매장을 여는 이유",
                 "프랜차이즈 본부와 가맹점의 힘의 균형 분석"],
    "소비자행동론": ["내가 최근에 한 고관여 구매의 의사결정 과정 기록",
                 "숏폼 리뷰가 고려상표군에 미치는 영향",
                 "구매 후 인지 부조화를 줄이려는 브랜드의 장치들",
                 "대학생 준거집단과 패션 소비"],
    "마케팅조사론": ["학식 만족도 설문 설계: 척도와 문항 순서",
                 "편의표본과 확률표본의 결과 차이 실험",
                 "설문 문항의 타당도·신뢰도 점검 방법",
                 "에브리타임 게시글을 활용한 탐색 조사"],
    "경영통계": ["카페 대기시간 데이터로 가설검정 해 보기",
              "공부 시간과 성적의 회귀분석",
              "표본 크기가 p값에 주는 영향 시뮬레이션",
              "평균과 중앙값이 다르게 말하는 사례 찾기"],
}
GENERIC_IDEAS = ["수업에서 다룬 개념 하나를 골라 실제 사례에 적용하기",
                 "서로 반대되는 두 사례를 비교해 기준 세우기",
                 "내 경험에서 출발해 이론으로 설명하기",
                 "최근 1년 안의 기사에서 주제 찾기"]

PLAN_STEPS = {
    "과제": ["요구사항과 평가 기준 확인하기", "자료 조사하고 참고문헌 모으기", "개요 짜기",
           "초안 쓰기", "검토하기: 맞춤법, 분량, 출처", "제출하고 제출 완료 화면 저장하기"],
    "시험": ["시험 범위와 유형 확인하기", "강의자료 1회독하며 용어 정리하기", "요약 노트 만들기",
           "예상 문제 풀기", "틀린 부분 다시 보기", "전날 가볍게 훑고 일찍 자기"],
}

# ─────────────────────────────────────────────────────────────
# 스타일
# ─────────────────────────────────────────────────────────────
CSS = """
<style>
@import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css');
/* ── 토큰 ─────────────────────────────────────────────
   paper 흰 바탕 / canvas 사이드바·면 / line 경계 / ink 본문 / sub 보조 / mute 흐림
   blue 주 색(로고의 남색 계열) / sun 형광펜(로고의 노랑, 오늘·키워드 강조에만) */
:root{--ink:#191C24;--sub:#4A5163;--mute:#8D94A5;--line:#E4E7EC;--line2:#EEF0F3;--paper:#FFFFFF;--canvas:#F5F6F8;--side:#F5F6F8;--card:#FFFFFF;
--blue:#4B57E8;--blue-deep:#3843C9;--blue-soft:#EEF0FF;--mark:#FFE58A;--sun:#FFC640;--hot:#E5484D;--ok:#0E9F6E;
--r-s:8px;--r-m:12px;--r-l:16px;}
html,body,.stApp,.stMarkdown,p,h1,h2,h3,h4,h5,label,button,input,textarea,select,li,td,th{
font-family:'Pretendard Variable',Pretendard,-apple-system,BlinkMacSystemFont,'Apple SD Gothic Neo','Malgun Gothic',sans-serif;}
.stApp{background:var(--paper);color:var(--ink);letter-spacing:-.01em;}
[data-testid="stHeader"]{background:transparent;}
[data-testid="stToolbar"]{right:12px;}
[data-testid="stMain"] .block-container{max-width:1240px;padding:2rem 2.4rem 9rem;}
.stMarkdown p{line-height:1.65;}

/* ── 사이드바: 워크스페이스형 ─────────────────────── */
[data-testid="stSidebar"]{background:var(--canvas);border-right:1px solid var(--line);}
[data-testid="stSidebar"]>div:first-child{padding-top:.4rem;}
[data-testid="stSidebarUserContent"]{padding:1rem .9rem 1.2rem;}
[data-testid="stSidebar"] [data-testid="stVerticalBlock"]{gap:.15rem;}
[data-testid="stSidebar"] .stButton>button{justify-content:flex-start;border:0;border-radius:var(--r-s);padding:.42rem .7rem;min-height:36px;font-size:14px;font-weight:550;color:var(--sub);background:transparent;box-shadow:none;}
[data-testid="stSidebar"] .stButton>button>div{justify-content:flex-start;width:100%;}
[data-testid="stSidebar"] .stButton>button p{font-size:14px;}
[data-testid="stSidebar"] .stButton>button:hover{background:#EBEDF1;color:var(--ink);}
[data-testid="stSidebar"] .stButton>button[kind="primary"]{background:#fff;color:var(--ink);font-weight:700;box-shadow:0 0 0 1px var(--line),0 1px 2px rgba(25,28,36,.05);}
[data-testid="stSidebar"] .stButton>button[kind="primary"] [data-testid="stIconMaterial"]{color:var(--blue);}
[data-testid="stSidebar"] .cm-new .stButton>button,[data-testid="stSidebar"] .st-key-nav_new button{background:var(--blue);color:#fff;justify-content:center;font-weight:700;min-height:42px;border-radius:10px;margin:2px 0 10px;box-shadow:0 4px 12px rgba(75,87,232,.25);}
[data-testid="stSidebar"] .st-key-nav_new button>div{justify-content:center;}
[data-testid="stSidebar"] .st-key-nav_new button:hover{background:var(--blue-deep);color:#fff;}
.cm-sec{font-size:12px;font-weight:650;color:var(--mute);padding:14px 10px 4px;}
.cm-folder{display:flex;align-items:center;gap:9px;font-size:13.5px;color:var(--sub);padding:5px 10px;}
.cm-folder i{width:9px;height:9px;border-radius:3px;flex:none;}
.cm-folder em{margin-left:auto;font-style:normal;font-size:12px;color:var(--mute);}
[data-testid="stSidebar"] [class*="st-key-fold_"] button{padding-left:.7rem;font-weight:500;}
[data-testid="stSidebar"] [class*="st-key-fold_"] button p{font-size:13.5px;}

/* ── 버튼·입력 ───────────────────────────────────── */
.stButton>button,.stDownloadButton>button,[data-testid="stFormSubmitButton"]>button,[data-testid="stPopover"] button{border-radius:10px;font-weight:600;border-color:var(--line);min-height:38px;color:var(--ink);}
[data-testid="stMain"] .stButton>button:hover,.stDownloadButton>button:hover{border-color:#C9CEE0;background:var(--canvas);color:var(--ink);}
.stButton>button:focus-visible,.stDownloadButton>button:focus-visible{outline:2px solid var(--blue);outline-offset:2px;}
[data-testid="stMain"] .stButton>button[kind="primary"],[data-testid="stFormSubmitButton"]>button[kind="primary"]{background:var(--blue);border-color:var(--blue);color:#fff;}
[data-testid="stMain"] .stButton>button[kind="primary"]:hover,[data-testid="stFormSubmitButton"]>button[kind="primary"]:hover{background:var(--blue-deep);border-color:var(--blue-deep);color:#fff;}
[data-testid="stMain"] .stButton>button[kind="tertiary"]{color:var(--sub);min-height:30px;padding:0 6px;}
[data-testid="stMain"] .stButton>button[kind="tertiary"]:hover{color:var(--blue-deep);background:transparent;}
.stTextInput input,.stTextArea textarea,[data-baseweb="select"]>div,.stDateInput input{border-radius:10px !important;}
[data-testid="stTextInputRootElement"],[data-testid="stTextArea"] [data-baseweb="textarea"]{border-radius:10px;}
[data-testid="stVerticalBlockBorderWrapper"]{border-radius:var(--r-l);}
[data-testid="stExpander"] details{border-radius:var(--r-m);border-color:var(--line);}
[data-testid="stExpander"] summary p{font-weight:600;font-size:14px;}
.stTabs [data-baseweb="tab-list"]{gap:2px;border-bottom:1px solid var(--line);}
.stTabs [data-baseweb="tab"]{height:40px;padding:0 12px;font-weight:600;color:var(--mute);}
.stTabs [aria-selected="true"]{color:var(--ink);}
.stTabs [data-baseweb="tab-highlight"]{background:var(--ink);height:2px;}
[data-testid="stFileUploaderDropzone"]{border-radius:var(--r-m);background:var(--canvas);border:1.5px dashed #CBD0DC;}
[data-testid="stAlert"]{border-radius:var(--r-m);}
.stButton>button p,.stDownloadButton>button p{white-space:normal;line-height:1.3;}

/* ── 채팅 ───────────────────────────────────────── */
div[data-testid="stChatMessage"]{background:transparent;padding:.35rem 0;gap:.7rem;}
div[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]){flex-direction:row-reverse;}
div[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stChatMessageAvatarUser"]{display:none;}
div[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stChatMessageContent"]{flex:0 1 auto;max-width:72%;background:var(--canvas);border-radius:16px 16px 4px 16px;padding:.55rem .95rem;}
div[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) [data-testid="stChatMessageContent"] p{margin:0;}
div[data-testid="stChatMessage"] [data-testid="stChatMessageAvatarCustom"] img{border-radius:9px;}
div[data-testid="stChatInput"]>div{border-radius:14px;border:1px solid var(--line);box-shadow:0 6px 24px rgba(25,28,36,.08);background:#fff;}
div[data-testid="stChatInput"]>div:focus-within{border-color:var(--blue);box-shadow:0 0 0 3px var(--blue-soft),0 6px 24px rgba(25,28,36,.08);}
[data-testid="stBottomBlockContainer"]{background:linear-gradient(transparent,#fff 30%);}

/* ── 브랜드·머리말 ──────────────────────────────── */
.cm-brand{display:flex;align-items:center;gap:10px;padding:4px 6px 14px;}
.cm-brand img{width:32px;height:32px;border-radius:9px;display:block;}
.cm-brand b{font-size:19px;font-weight:800;letter-spacing:-.04em;color:var(--ink);display:block;line-height:1.1;}
.cm-brand span{font-size:11.5px;color:var(--mute);}
.cm-me{display:flex;gap:10px;align-items:center;margin-top:16px;padding:10px;border-radius:var(--r-m);background:#fff;border:1px solid var(--line);font-size:12px;color:var(--mute);line-height:1.5;}
.cm-me .av{width:34px;height:34px;border-radius:50%;background:var(--blue-soft);color:var(--blue-deep);font-weight:800;display:flex;align-items:center;justify-content:center;flex:none;font-size:14px;}
.cm-me b{color:var(--ink);font-size:13.5px;display:block;}
.cm-hero{display:flex;align-items:center;gap:14px;margin:0 0 28px;}
.cm-hero img{width:52px;height:52px;border-radius:14px;}
.cm-hero b{font-size:26px;font-weight:800;letter-spacing:-.05em;color:var(--ink);line-height:1;}

.cm-crumb{font-size:13px;color:var(--mute);margin:0 0 6px;display:flex;gap:6px;align-items:center;}
.cm-crumb b{color:var(--sub);font-weight:600;}
.cm-h1{font-size:26px;font-weight:750;letter-spacing:-.035em;line-height:1.3;color:var(--ink);margin:0 0 6px;}
.cm-h1 mark,.cm-mark{background:none;color:inherit;padding:0;}
.cm-mark{background:linear-gradient(transparent 58%,var(--mark) 58%);}
.cm-lead{font-size:14.5px;color:var(--sub);line-height:1.7;margin:0 0 22px;max-width:64ch;}
.cm-big{font-size:44px;font-weight:800;letter-spacing:-.05em;line-height:1.18;color:var(--ink);margin:0 0 16px;}
.cm-big .hl{background:linear-gradient(transparent 62%,var(--mark) 62%,var(--mark) 92%,transparent 92%);}
.cm-h2{font-size:15.5px;font-weight:700;letter-spacing:-.02em;color:var(--ink);margin:4px 0 10px;display:flex;align-items:center;gap:8px;}
.cm-h2 em{font-style:normal;font-size:13px;color:var(--mute);font-weight:600;}
.cm-note{font-size:12.5px;color:var(--mute);line-height:1.6;}
.cm-demo{display:inline-block;font-size:11.5px;font-weight:650;color:var(--blue-deep);background:var(--blue-soft);border-radius:6px;padding:2px 7px;}

.cm-chip{display:inline-flex;align-items:center;gap:4px;font-size:12px;font-weight:650;border-radius:6px;padding:1px 8px;line-height:1.7;background:var(--canvas);color:var(--sub);white-space:nowrap;}
.cm-dday{font-size:12px;font-weight:750;border-radius:6px;padding:1px 8px;background:var(--blue-soft);color:var(--blue-deep);font-variant-numeric:tabular-nums;}
.cm-dday.hot{background:#FDECEC;color:var(--hot);}
.cm-dday.done{background:var(--canvas);color:var(--mute);}

/* ── 목록 행 ───────────────────────────────────── */
.cm-row{display:flex;gap:12px;align-items:flex-start;padding:11px 2px;border-bottom:1px solid var(--line2);}
.cm-row:last-child{border-bottom:0;}
.cm-row .t{width:46px;flex:none;font-size:12.5px;font-weight:650;color:var(--sub);padding-top:1px;font-variant-numeric:tabular-nums;}
.cm-row .bar{width:3px;align-self:stretch;border-radius:3px;flex:none;}
.cm-row .b{font-size:14px;font-weight:600;color:var(--ink);line-height:1.4;}
.cm-row .s{font-size:12px;color:var(--mute);margin-top:2px;}
.cm-empty{font-size:13px;color:var(--mute);padding:14px 0;}
.cm-cheer{display:flex;align-items:center;gap:14px;padding:18px 20px;border-radius:var(--r-l);background:var(--canvas);margin:4px 0 12px;}
.cm-cheer img{width:40px;height:40px;border-radius:11px;flex:none;}
.cm-cheer b{display:block;font-size:14.5px;font-weight:700;color:var(--ink);}
.cm-cheer span{font-size:13px;color:var(--sub);}

.cm-alert{border-radius:var(--r-m);padding:13px 15px;background:#fff;border:1px solid var(--line);margin-bottom:8px;}
.cm-alert .k{font-size:12px;font-weight:700;color:var(--blue-deep);}
.cm-alert .b{font-size:14.5px;font-weight:700;color:var(--ink);margin:3px 0;}
.cm-alert .s{font-size:12.5px;color:var(--sub);}

.cm-cand{border-radius:var(--r-l);background:#fff;border:1px solid var(--line);padding:15px 18px;margin:6px 0 6px;box-shadow:0 1px 2px rgba(25,28,36,.04),0 8px 24px rgba(25,28,36,.06);max-width:560px;}
.cm-cand .b{font-size:16px;font-weight:750;letter-spacing:-.02em;margin:8px 0 10px;}
.cm-cand dl{display:grid;grid-template-columns:64px 1fr;gap:5px 10px;margin:0;font-size:13px;}
.cm-cand dt{color:var(--mute);font-weight:550;}
.cm-cand dd{margin:0;color:var(--ink);font-weight:550;}
.cm-ok{font-size:13px;font-weight:650;color:var(--ok);}

.cm-shot{border-radius:var(--r-m);background:#fff;border:1px solid var(--line);padding:14px 16px;max-width:420px;font-size:13px;line-height:1.7;color:var(--ink);box-shadow:0 8px 24px rgba(25,28,36,.06);}
.cm-shot .bar{font-size:11px;color:var(--mute);border-bottom:1px solid var(--line);padding-bottom:6px;margin-bottom:8px;display:flex;justify-content:space-between;}
.cm-shot b{font-size:14px;}

/* ── 캘린더 ─────────────────────────────────────── */
.cm-cal{display:block;border:1px solid var(--line);border-radius:var(--r-l);overflow:hidden;background:#fff;}
.cm-calhd{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));border-bottom:1px solid var(--line);background:var(--canvas);}
.cm-calhd div{font-size:12px;font-weight:650;color:var(--mute);padding:9px 10px;}
.cm-wk{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));grid-auto-rows:min-content;align-content:start;min-height:112px;padding-bottom:8px;border-bottom:1px solid var(--line2);background-image:linear-gradient(to right,var(--line2) 1px,transparent 1px);background-size:calc(100% / 7) 100%;}
.cm-wk:last-child{border-bottom:0;}
.cm-wk .dn{padding:7px 8px 3px;}
.cm-wk .dn span{font-size:12.5px;font-weight:650;color:var(--sub);display:inline-flex;width:24px;height:24px;align-items:center;justify-content:center;border-radius:50%;}
.cm-wk .dn.out span{color:#C9CDD8;}
.cm-wk .dn.sel span{box-shadow:0 0 0 2px var(--blue);color:var(--blue-deep);}
.cm-wk .dn.today span{background:var(--ink);color:#fff;}
.cm-wk .span{margin:2px 5px;border-radius:5px;font-size:11.5px;font-weight:650;padding:2px 8px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}
.cm-wk .stack{padding:0 5px;min-width:0;}
.cm-wk .stack.out{opacity:.5;}
.cm-wk .e{display:block;white-space:normal;overflow:visible;font-size:11.5px;font-weight:600;line-height:1.35;border-radius:5px;padding:2px 6px;margin-top:3px;}
.cm-wk .e>span{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;word-break:break-all;}
.cm-wk .more{font-size:11px;color:var(--mute);margin-top:3px;padding-left:4px;}
.cm-week{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:6px;}
.cm-week .col{background:#fff;border:1px solid var(--line);border-radius:var(--r-m);padding:10px 8px 12px;min-height:300px;}
.cm-week .col.sel{border-color:var(--blue);}
.cm-week .hd{font-size:12px;font-weight:650;color:var(--mute);margin-bottom:8px;padding-left:2px;}
.cm-week .hd b{font-size:15px;color:var(--ink);margin-left:3px;}
.cm-week .col.today .hd b{background:var(--ink);color:#fff;border-radius:50%;display:inline-flex;width:26px;height:26px;align-items:center;justify-content:center;}
.cm-week .w{border-radius:8px;padding:7px 8px;margin-bottom:6px;}
.cm-week .w small{display:block;font-size:10.5px;font-weight:650;opacity:.8;}
.cm-week .w b{display:block;font-size:12.5px;font-weight:700;line-height:1.35;word-break:break-all;}
.cm-week .w span{display:block;font-size:11px;opacity:.85;margin-top:2px;}
.cm-week .none{font-size:11.5px;color:#C9CDD8;padding:4px 2px;}
.cm-legend{display:flex;gap:6px;flex-wrap:wrap;margin-top:14px;align-items:center;}
.cm-legend .sep{width:1px;height:16px;background:var(--line);margin:0 4px;}

/* ── 시간표 ─────────────────────────────────────── */
.cm-tt{display:grid;grid-template-columns:44px repeat(5,minmax(0,1fr));background:#fff;border:1px solid var(--line);border-radius:var(--r-l);overflow:hidden;}
.cm-tt .hd{font-size:12.5px;font-weight:650;color:var(--sub);text-align:center;padding:10px 0;border-bottom:1px solid var(--line);background:var(--canvas);}
.cm-tt .hd.on{color:var(--blue-deep);background:var(--blue-soft);}
.cm-tt .hours div{height:60px;font-size:11px;color:var(--mute);text-align:right;padding:4px 8px 0 0;font-variant-numeric:tabular-nums;}
.cm-tt .col{position:relative;border-left:1px solid var(--line2);background-image:linear-gradient(var(--line2) 1px,transparent 1px);background-size:100% 60px;}
.cm-tt .blk{position:absolute;left:4px;right:4px;border-radius:8px;padding:7px 9px;overflow:hidden;}
.cm-tt .blk b{display:block;font-size:12.5px;font-weight:700;line-height:1.3;}
.cm-tt .blk span{font-size:11px;opacity:.85;}

/* ── 과제 보드 ─────────────────────────────────── */
.cm-task{background:#fff;border:1px solid var(--line);border-radius:var(--r-m);padding:13px 14px 12px;margin-bottom:4px;}
.cm-task .top{display:flex;justify-content:space-between;align-items:center;margin-bottom:7px;}
.cm-task .top span{display:inline-flex;gap:5px;flex-wrap:wrap;}
.cm-task .b{font-size:14.5px;font-weight:700;letter-spacing:-.01em;line-height:1.4;}
.cm-task .s{font-size:12px;color:var(--mute);margin-top:3px;}
.cm-track{display:flex;gap:3px;margin-top:11px;}
.cm-track i{flex:1;height:4px;border-radius:4px;background:var(--line2);}
.cm-track i.on{background:var(--blue);opacity:.4;}
.cm-track i.now{background:var(--hot);}
.cm-colhd{font-size:13px;font-weight:700;color:var(--sub);margin:0 0 10px;display:flex;gap:6px;align-items:center;padding:6px 10px;background:var(--canvas);border-radius:8px;}
.cm-colhd em{font-style:normal;font-size:12px;color:var(--mute);font-weight:600;margin-left:auto;}

.cm-term{background:#fff;border:1px solid var(--line);border-radius:var(--r-m);padding:13px 16px;margin-bottom:8px;}
.cm-term .b{font-size:15px;font-weight:750;}
.cm-term .o{font-size:13px;color:var(--blue);font-weight:600;margin-left:8px;}
.cm-term p{font-size:13.5px;color:var(--sub);line-height:1.65;margin:5px 0 0;}
.cm-steps{counter-reset:s;display:flex;gap:6px;margin:0 0 22px;padding:0;list-style:none;}
.cm-steps li{counter-increment:s;flex:1;font-size:13px;font-weight:600;color:var(--mute);border-top:3px solid var(--line);padding-top:8px;}
.cm-steps li:before{content:counter(s) ". ";}
.cm-steps li.on{color:var(--ink);border-color:var(--blue);}
.cm-steps li.done{color:var(--sub);border-color:#B9BFF5;}
.cm-detail{background:#fff;border:1px solid var(--line);border-radius:var(--r-m);padding:14px 15px;margin:4px 0 8px;}
.cm-detail .top{display:flex;gap:6px;align-items:center;margin-bottom:7px;}
.cm-detail .top .cm-dday{margin-left:auto;}
.cm-detail .b{font-size:15px;font-weight:750;letter-spacing:-.02em;line-height:1.4;}
.cm-detail .s{font-size:12px;color:var(--mute);margin-top:3px;}
.cm-detail .now{margin-top:10px;font-size:13px;font-weight:600;color:var(--blue-deep);background:var(--blue-soft);border-radius:8px;padding:8px 10px;}
.cm-pts{margin:8px 0 0;padding-left:18px;font-size:13.5px;color:var(--ink);line-height:1.75;}

/* ── 홈: 기록 허브 ─────────────────────────────── */
.st-key-hub{border:1px solid var(--line);border-radius:20px;padding:22px 22px 18px;background:linear-gradient(180deg,#F4F5FF 0%,#fff 70%);}
.cm-hubhd h3{font-size:19px;font-weight:750;letter-spacing:-.03em;margin:0 0 2px;padding:0;color:var(--ink);}
.cm-hubhd p{font-size:13.5px;color:var(--sub);margin:0 0 6px;}
[class*="st-key-src_"]{background:#fff;}
[class*="st-key-ft_"]{border:1px solid var(--line);border-radius:var(--r-l);overflow:hidden;background:#fff;gap:0 !important;}
[class*="st-key-ft_"] [data-testid="stHorizontalBlock"]{border-top:1px solid var(--line2);padding:6px 14px 6px 0;}
[class*="st-key-ft_"] [data-testid="stHorizontalBlock"]:hover{background:#FAFBFC;}
[class*="st-key-ft_"] .cm-fh{margin:0;padding-right:calc(11% + 20px);}
[class*="st-key-ft_"] .cm-fr{border:0;min-height:48px;}
[class*="st-key-ft_"] .stButton>button{min-height:32px;font-size:13px;}
.cm-src{display:flex;gap:12px;align-items:flex-start;padding:4px 2px 10px;}
.cm-src .ic{width:38px;height:38px;border-radius:10px;display:flex;align-items:center;justify-content:center;font-size:19px;flex:none;}
.cm-src b{display:block;font-size:14.5px;font-weight:700;color:var(--ink);}
.cm-src span{font-size:12.5px;color:var(--mute);line-height:1.5;}
[class*="st-key-src_"] [data-testid="stVerticalBlockBorderWrapper"],[class*="st-key-src_"]{border-radius:14px;}
.cm-stat{display:flex;gap:26px;margin:2px 0 18px;flex-wrap:wrap;}
.cm-stat div{font-size:13px;color:var(--mute);}
.cm-stat b{font-size:20px;color:var(--ink);font-weight:750;margin-right:4px;font-variant-numeric:tabular-nums;}

/* 파일 목록(최근 노트) */
.cm-ftab{border:1px solid var(--line);border-radius:var(--r-l);overflow:hidden;background:#fff;}
.cm-fh,.cm-fr{display:grid;grid-template-columns:minmax(0,1fr) 130px 96px;gap:12px;align-items:center;padding:0 16px;}
.cm-fh{height:38px;font-size:12px;font-weight:650;color:var(--mute);background:var(--canvas);border-bottom:1px solid var(--line);}
.cm-fr{min-height:56px;border-bottom:1px solid var(--line2);font-size:13px;color:var(--sub);}
.cm-fr:last-child{border-bottom:0;}
.cm-fr .nm{display:flex;gap:11px;align-items:center;min-width:0;}
.cm-fr .nm .ic{width:30px;height:30px;border-radius:8px;display:flex;align-items:center;justify-content:center;font-size:15px;flex:none;}
.cm-fr .nm b{display:block;font-size:14px;font-weight:650;color:var(--ink);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}
.cm-fr .nm small{display:block;font-size:12px;color:var(--mute);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}

/* 노트 상세: 스크립트 + AI 패널 */
.cm-meta{display:flex;gap:6px;align-items:center;flex-wrap:wrap;margin:0 0 18px;font-size:13px;color:var(--mute);}
.cm-script{border:1px solid var(--line);border-radius:var(--r-l);background:#fff;padding:6px 0;}
.cm-seg{display:grid;grid-template-columns:62px minmax(0,1fr);gap:6px;padding:10px 20px 10px 14px;}
.cm-seg:hover{background:#FAFBFC;}
.cm-seg .ts{font-size:12px;font-weight:650;color:var(--blue);font-variant-numeric:tabular-nums;padding-top:3px;}
.cm-seg .tx{font-size:15px;line-height:1.75;color:var(--ink);}
.cm-seg .tx mark,.cm-body mark{background:linear-gradient(transparent 55%,var(--mark) 55%);color:inherit;padding:0 1px;}
.cm-body{border:1px solid var(--line);border-radius:var(--r-l);background:#fff;padding:18px 22px;font-size:15px;line-height:1.8;color:var(--ink);white-space:pre-wrap;}
.cm-sum{font-size:14.5px;line-height:1.8;color:var(--ink);margin:2px 0 12px;}
.cm-kw{display:flex;flex-wrap:wrap;gap:6px;margin:4px 0 12px;}
.cm-kw span{font-size:13px;font-weight:600;padding:4px 10px;border-radius:999px;border:1px solid var(--line);background:#fff;color:var(--ink);}
.cm-kw span em{font-style:normal;color:var(--mute);font-weight:500;margin-left:4px;}
.cm-qa{padding:10px 0;border-bottom:1px solid var(--line2);}
.cm-qa .q{font-size:13.5px;font-weight:700;color:var(--ink);}
.cm-qa .a{font-size:13.5px;color:var(--sub);line-height:1.7;margin-top:4px;}
.st-key-ai_panel{position:sticky;top:1.2rem;}

/* 첫 화면 데모 */
.cm-demobox{max-width:440px;margin:26px 0 0 auto;background:var(--canvas);border:1px solid var(--line);border-radius:24px;padding:22px 20px 20px;display:flex;flex-direction:column;gap:10px;}
.cm-s{opacity:0;animation-duration:20s;animation-iteration-count:infinite;animation-timing-function:ease-out;}
.cm-s.s1{animation-name:cmS1}.cm-s.s2{animation-name:cmS2}.cm-s.s3{animation-name:cmS3}.cm-s.s4{animation-name:cmS4}.cm-s.s5{animation-name:cmS5}.cm-s.s6{animation-name:cmS6}
@keyframes cmS1{0%{opacity:0;transform:translateY(10px)}3%,95%{opacity:1;transform:none}100%{opacity:0}}
@keyframes cmS2{0%,11%{opacity:0;transform:translateY(10px)}14%,95%{opacity:1;transform:none}100%{opacity:0}}
@keyframes cmS3{0%,26%{opacity:0;transform:translateY(10px)}29%,95%{opacity:1;transform:none}100%{opacity:0}}
@keyframes cmS4{0%,40%{opacity:0;transform:translateY(10px)}43%,95%{opacity:1;transform:none}100%{opacity:0}}
@keyframes cmS5{0%,54%{opacity:0;transform:translateY(10px)}57%,95%{opacity:1;transform:none}100%{opacity:0}}
@keyframes cmS6{0%,66%{opacity:0;transform:translateY(10px)}69%,95%{opacity:1;transform:none}100%{opacity:0}}
.cm-s.me{display:flex;justify-content:flex-end;}
.cm-s.me span{background:var(--blue);color:#fff;font-size:13.5px;font-weight:550;border-radius:16px 16px 4px 16px;padding:9px 14px;max-width:80%;}
.cm-s.mate{display:flex;gap:9px;align-items:flex-start;}
.cm-s.mate img{width:30px;height:30px;border-radius:9px;flex:none;}
.cm-s.mate .bub{background:#fff;color:var(--ink);font-size:13.5px;line-height:1.55;border-radius:4px 16px 16px 16px;padding:10px 14px;max-width:84%;border:1px solid var(--line);}
.cm-s .mini{margin-top:9px;border:1px solid var(--line);border-radius:12px;padding:10px 12px;}
.cm-s .mini b{display:block;font-size:14.5px;font-weight:750;margin:6px 0 1px;}
.cm-s .mini small{font-size:12px;color:var(--mute);}
.cm-s .saved{margin-top:8px;display:table;font-size:11.5px;font-weight:650;color:var(--blue-deep);background:var(--blue-soft);border-radius:6px;padding:3px 9px;}
.cm-s.cal{background:#fff;border-radius:16px;padding:11px 12px 12px;border:1px solid var(--line);}
.cm-s.cal .ok{font-size:12px;font-weight:700;color:var(--ok);margin-bottom:8px;}
.cm-s.cal .wk{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:4px;}
.cm-s.cal .d{text-align:center;min-height:62px;}
.cm-s.cal .d small{display:block;font-size:10.5px;color:var(--mute);font-weight:600;}
.cm-s.cal .d b{display:inline-flex;width:24px;height:24px;align-items:center;justify-content:center;border-radius:50%;font-size:12.5px;color:var(--sub);margin-top:2px;}
.cm-s.cal .d.on b{background:var(--ink);color:#fff;}
.cm-s.cal .d i{display:block;font-style:normal;font-size:9.5px;font-weight:650;border-radius:5px;padding:2px 1px;margin-top:3px;white-space:nowrap;overflow:hidden;}
.cm-s.al{background:#fff;border:1px solid var(--line);border-left:4px solid var(--sun);border-radius:12px;padding:10px 14px;}
.cm-s.al b{display:block;font-size:12.5px;font-weight:750;color:#8A6200;}
.cm-s.al span{font-size:13px;color:var(--ink);}
.cm-feat{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin:26px 0 22px;max-width:620px;}
.cm-feat div{font-size:13px;color:var(--sub);line-height:1.55;border-top:2px solid var(--ink);padding-top:10px;}
.cm-feat b{display:block;font-size:14.5px;color:var(--ink);margin-bottom:3px;}


/* ── 상단 바(다글로식) ─────────────────────────── */
[data-testid="stMain"] .block-container{padding-top:.9rem;}
.st-key-topbar{border-bottom:1px solid var(--line);padding:0 0 10px;margin:0 0 4px;}
.st-key-topbar .stButton>button{min-height:40px;font-size:15px;font-weight:600;color:var(--ink);border-radius:10px;padding:0 12px;}
.st-key-topbar .stButton>button p{font-size:15px;white-space:nowrap;overflow:visible;text-overflow:clip;}
.st-key-topbar .stButton>button{white-space:nowrap;min-width:max-content;}
.st-key-subnav .stButton>button{min-height:46px !important;padding:0 14px;}
.st-key-topbar .stButton>button[kind="tertiary"]{color:var(--ink);}
.st-key-topbar .stButton>button[kind="tertiary"]:hover{background:var(--canvas);color:var(--ink);}
.st-key-topbar .stButton>button[kind="primary"]{background:var(--canvas);border-color:transparent;color:var(--ink);}
.st-key-topbar .stButton>button[kind="primary"]:hover{background:#ECEEF2;color:var(--ink);border-color:transparent;}
.st-key-topbar [class*="st-key-top_"]:not(.st-key-top_logo):not(.st-key-top_ai):not(.st-key-top_new):not(.st-key-top_me):not(.st-key-top_price) button p::after{content:"";display:inline-block;width:6px;height:6px;border-right:1.6px solid var(--mute);border-bottom:1.6px solid var(--mute);transform:rotate(45deg);margin:0 2px 4px 9px;}
.st-key-top_logo button p{font-size:24px !important;font-weight:800;letter-spacing:-.05em;color:var(--ink);display:flex;align-items:center;gap:9px;}
.st-key-top_logo button p::before{content:"";width:32px;height:32px;border-radius:9px;background:var(--logo) center/cover;display:inline-block;}
.st-key-top_logo button:hover{background:transparent !important;}
.st-key-top_new button{background:var(--blue) !important;border-color:var(--blue) !important;color:#fff !important;}
.st-key-top_new button:hover{background:var(--blue-deep) !important;}
.st-key-top_ai button{border-color:var(--blue) !important;color:var(--blue-deep) !important;}
.st-key-top_ai button:hover{background:var(--blue-soft) !important;}
.st-key-top_me button{width:38px;height:38px;min-height:38px !important;border-radius:50% !important;background:var(--blue-soft) !important;color:var(--blue-deep) !important;padding:0 !important;}
.st-key-top_me button p{font-size:13px !important;font-weight:800;overflow:hidden;}
[class*="st-key-menu_panel"]{background:#fff;border:1px solid var(--line);border-radius:16px;padding:10px 10px 22px;overflow:visible;box-shadow:0 18px 48px rgba(25,28,36,.14),0 2px 6px rgba(25,28,36,.05);margin:2px 0 18px;width:380px;max-width:100%;gap:2px !important;animation:cmDrop .16s ease-out;}
.st-key-menu_panel_0{margin-left:8.5% !important;}.st-key-menu_panel_1{margin-left:16% !important;}
.st-key-menu_panel_2{margin-left:23% !important;}.st-key-menu_panel_3{margin-left:29.5% !important;}
@keyframes cmDrop{from{opacity:0;transform:translateY(-6px)}to{opacity:1;transform:none}}
[class*="st-key-menu_panel"] .cm-msec{padding:10px 12px 4px;border-top:1px solid var(--line2);margin-top:4px;}
[class*="st-key-menu_panel"] .cm-msec.first{border-top:0;margin-top:0;}
[class*="st-key-menu_panel"] .cm-mic{width:38px;height:38px;border-radius:10px;font-size:18px;}
[class*="st-key-mi_"]{border-radius:12px;padding:10px 10px;min-height:72px;}
[class*="st-key-menu_panel"] [data-testid="stVerticalBlock"]{overflow:visible;}
[class*="st-key-mi_"]:hover{background:var(--canvas);}
[class*="st-key-mi_"] [data-testid="stVerticalBlock"]{gap:0;}
[class*="st-key-mb_"] button{min-height:24px !important;padding:0 !important;font-weight:700;color:var(--ink) !important;justify-content:flex-start;}
[class*="st-key-mb_"] button p{font-size:15px;text-align:left;}
[class*="st-key-mb_"] button:hover p{color:var(--blue-deep);}
.cm-mic{width:44px;height:44px;border-radius:12px;display:flex;align-items:center;justify-content:center;font-size:20px;}
.cm-mic i{width:12px;height:12px;border-radius:4px;display:block;}
.cm-mdesc{font-size:13px;color:var(--mute);line-height:1.45;margin-top:1px;}
.cm-msec{font-size:12.5px;font-weight:650;color:var(--mute);padding:2px 8px 6px;}
.st-key-subnav{border-bottom:1px solid var(--line);margin:0 0 22px;}
.st-key-subnav .stButton>button{border:0;border-radius:0;background:transparent;min-height:42px;color:var(--mute);font-weight:600;border-bottom:2px solid transparent;box-shadow:none;}
.st-key-subnav .stButton>button:hover{background:transparent;color:var(--ink);}
.st-key-subnav .stButton>button[kind="primary"]{background:transparent;color:var(--ink);border-bottom-color:var(--ink);}
.st-key-subnav .stButton>button[kind="primary"]:hover{background:transparent;color:var(--ink);border-color:transparent transparent var(--ink);}
.cm-dot{display:inline-block;width:12px;height:12px;border-radius:4px;margin:0 10px 3px 0;vertical-align:middle;}

/* ── 요금제 ── */
.cm-plan{position:relative;border:1px solid var(--line);border-radius:20px;padding:26px 24px 18px;background:#fff;min-height:430px;margin-bottom:10px;}
.cm-plan.best{border:2px solid var(--blue);box-shadow:0 16px 40px rgba(75,87,232,.16);}
.cm-plan .tag{position:absolute;top:-12px;left:22px;background:var(--blue);color:#fff;font-size:12px;font-weight:700;padding:3px 10px;border-radius:999px;}
.cm-plan b{display:block;font-size:20px;font-weight:800;color:var(--ink);}
.cm-plan small{font-size:13px;color:var(--mute);}
.cm-plan .pr{font-size:34px;font-weight:800;letter-spacing:-.04em;margin:14px 0 16px;color:var(--ink);}
.cm-plan .pr em{font-style:normal;font-size:15px;color:var(--mute);font-weight:600;margin-left:2px;}
.cm-plan ul{list-style:none;padding:16px 0 0;margin:0;border-top:1px solid var(--line2);}
.cm-plan li{font-size:14px;color:var(--sub);padding:5px 0 5px 24px;position:relative;line-height:1.5;}
.cm-plan li:before{content:"✓";position:absolute;left:2px;color:var(--blue);font-weight:800;}

/* ── 홈: 세 가지만 ─────────────────────────────── */
.st-key-home{margin:26px 0 0;gap:18px;}
.cm-hello{font-size:32px !important;margin:2px 0 14px !important;}
.cm-sec2{font-size:19px;font-weight:750;letter-spacing:-.03em;color:var(--ink);margin:6px 0 2px;}
[class*="st-key-qa_"] .cm-src{padding:6px 2px 14px;}
[class*="st-key-qa_"] .cm-src .ic{width:46px;height:46px;border-radius:50%;font-size:21px;}
[class*="st-key-qa_"] .cm-src b{font-size:17px;margin:2px 0 3px;}
.st-key-h_pills .stButton>button{border-radius:999px;min-height:42px;font-size:14px;}
.st-key-h_banner{border:1px solid var(--line);border-radius:18px;padding:16px 20px;background:#fff;}
.st-key-h_banner .stButton>button{background:var(--ink);color:#fff;border-color:var(--ink);border-radius:999px;min-height:44px;}
.st-key-h_banner .stButton>button:hover{background:#000;color:#fff;}
.cm-ban{display:flex;gap:14px;align-items:center;}
.cm-ban .cm-dday{font-size:15px;padding:8px 12px;border-radius:12px;}
.cm-ban b{display:block;font-size:16px;font-weight:750;color:var(--ink);}
.cm-ban small{font-size:13px;color:var(--sub);}
.st-key-h_chat{position:sticky;top:1rem;border:1px solid var(--line);border-radius:20px;background:linear-gradient(180deg,#fff 0%,#F6F7FF 100%);padding:16px 18px 14px;min-height:calc(100vh - 140px);gap:8px !important;box-shadow:0 8px 30px rgba(25,28,36,.06);}
.cm-chathd{display:flex;gap:10px;align-items:center;padding-bottom:12px;border-bottom:1px solid var(--line);}
.cm-chathd img{width:30px;height:30px;border-radius:9px;}
.cm-chathd b{font-size:16px;font-weight:750;}
.cm-chatbody{padding:40px 2px 6px;}
.cm-chatq{font-size:22px;font-weight:750;letter-spacing:-.03em;line-height:1.4;color:var(--ink);margin-bottom:14px;}
.cm-chatsug{font-size:14px;line-height:1.65;color:var(--sub);background:#fff;border:1px solid var(--line);border-radius:4px 14px 14px 14px;padding:11px 14px;margin-bottom:6px;}
.st-key-h_chat .stButton>button{border-radius:999px;min-height:40px;font-size:14px;justify-content:flex-start;background:#fff;}
.st-key-h_chat .stButton>button[kind="primary"]{background:var(--blue);color:#fff;}
.st-key-h_chat [data-testid="stChatInput"]{margin-top:auto;}
.cm-sub{font-size:15px;color:var(--sub);margin:-2px 0 6px;}
.cm-sub b{color:var(--blue-deep);}
.cm-kpi{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;}
.cm-kpi div{background:#fff;border:1px solid var(--line);border-radius:16px;padding:16px 18px;}
.cm-kpi small{display:block;font-size:12.5px;font-weight:650;color:var(--mute);}
.cm-kpi b{display:block;font-size:30px;font-weight:800;letter-spacing:-.04em;color:var(--ink);line-height:1.2;margin-top:4px;font-variant-numeric:tabular-nums;}
.cm-kpi b em{font-style:normal;font-size:14px;color:var(--mute);font-weight:600;margin-left:3px;}
.cm-kpi span{font-size:12px;color:var(--sub);}
.cm-kpi div.hot b{color:var(--hot);}
.cm-kpi div.main{background:var(--ink);border-color:var(--ink);}
.cm-kpi div.main small,.cm-kpi div.main span,.cm-kpi div.main b em{color:#B7BCCB;}
.cm-kpi div.main b{color:#fff;}
.st-key-h_week,.st-key-h_notes{border:1px solid var(--line);border-radius:18px;padding:18px 20px;background:#fff;}
.cm-strip{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:6px;}
.cm-strip .d{border-radius:12px;padding:10px 8px;min-height:104px;background:var(--canvas);}
.cm-strip .d small{font-size:11.5px;font-weight:650;color:var(--mute);}
.cm-strip .d b{display:block;font-size:18px;font-weight:750;color:var(--ink);margin:1px 0 6px;}
.cm-strip .d.today{background:var(--blue);}
.cm-strip .d.today small,.cm-strip .d.today b{color:#fff;}
.cm-strip .d.past{opacity:.5;}
.cm-strip .e{display:block;font-size:11px;font-weight:600;border-radius:5px;padding:2px 5px;margin-top:3px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;}
.cm-strip .more{font-size:10.5px;color:var(--mute);margin-top:3px;}
.cm-strip .d.today .more{color:#DDE1FF;}
[class*="st-key-qa_"]{border:1px solid var(--line);border-radius:16px;padding:14px 16px 12px;background:#fff;transition:border-color .15s,box-shadow .15s;}
[class*="st-key-qa_"]:hover{border-color:#C9CEF5;box-shadow:0 8px 24px rgba(75,87,232,.10);}
[class*="st-key-qa_"] .stButton>button{min-height:32px;font-size:13px;}
.st-key-h_sugg{padding:20px 22px !important;}
.cm-hello{font-size:30px;margin-bottom:10px;}
.st-key-h_sugg,.st-key-h_alert,.st-key-h_class{border:1px solid var(--line);border-radius:18px;padding:18px 20px;background:#fff;}
.st-key-h_sugg{background:var(--blue-soft);border-color:#DDE1FF;}
.cm-bub{display:flex;gap:12px;align-items:flex-start;}
.cm-bub img{width:38px;height:38px;border-radius:11px;flex:none;}
.cm-bub p{margin:0;font-size:16px;line-height:1.65;color:var(--ink);padding-top:6px;}
.st-key-h_sugg .stButton{margin-left:50px;}
@media (prefers-reduced-motion:reduce){.cm-s{animation:none;opacity:1;}}
@media (max-width:760px){
[data-testid="stMain"] .block-container{padding:1.2rem 1rem 9rem;}
.cm-h1{font-size:22px;}.cm-big{font-size:32px;}
.cm-demobox{margin:18px auto 0;}
.cm-week{grid-template-columns:repeat(2,minmax(0,1fr));}
.cm-wk{min-height:78px;}.cm-wk .e{font-size:10px;padding:2px 4px;}.cm-wk .e>span{-webkit-line-clamp:1;}
.cm-fh,.cm-fr{grid-template-columns:minmax(0,1fr) 84px;}.cm-fh>:nth-child(2),.cm-fr>:nth-child(2){display:none;}
.cm-seg{grid-template-columns:50px minmax(0,1fr);padding:9px 12px 9px 8px;}
.cm-feat{grid-template-columns:1fr;}
.st-key-topbar [data-testid="stHorizontalBlock"]{flex-wrap:nowrap;overflow-x:auto;}
.st-key-topbar [data-testid="stColumn"]{min-width:fit-content !important;width:auto !important;flex:0 0 auto !important;}
.st-key-topbar [data-testid="stColumn"]:nth-child(6){display:none;}
.st-key-h_sugg .stButton{margin-left:0;}
.cm-hello{font-size:24px;}
.cm-kpi{grid-template-columns:repeat(2,minmax(0,1fr));}
.cm-strip .d{min-height:70px;padding:6px 4px;}.cm-strip .e{display:none;}
[class*="st-key-menu_panel"]{margin-left:0 !important;width:100%;}
}
/* ── 전체 점검 보정 ───────────────────────────── */
html,body,.stApp,.stMarkdown p,.cm-lead,.cm-note,li,label{word-break:keep-all;overflow-wrap:break-word;}
[data-testid="stHeaderActionElements"],h1 a[href^="#"],h2 a[href^="#"],h3 a[href^="#"]{display:none !important;}
[data-testid="stMainBlockContainer"],[data-testid="stMain"] .block-container{max-width:1240px !important;padding-left:2.4rem !important;padding-right:2.4rem !important;margin:0 auto;}
[data-testid="stBottomBlockContainer"]{max-width:1240px;margin:0 auto;padding-left:2.4rem;padding-right:2.4rem;}
.cm-lead{max-width:72ch;}
/* 주 색: 빨간 기본색이 보이지 않게 */
.stButton>button[kind="primary"],[data-testid="stBaseButton-primary"],[data-testid="stBaseButton-primaryFormSubmit"],
[data-testid="stFormSubmitButton"]>button[kind="primary"],[data-testid="stPopoverBody"] button[kind="primary"]{background:var(--blue) !important;border-color:var(--blue) !important;color:#fff !important;}
.stButton>button[kind="primary"]:hover,[data-testid="stBaseButton-primaryFormSubmit"]:hover{background:var(--blue-deep) !important;border-color:var(--blue-deep) !important;}
.stTabs [data-baseweb="tab-highlight"]{background:var(--blue) !important;}
[data-testid="stBaseButton-segmented_controlActive"],[data-testid="stBaseButton-pillsActive"]{background:var(--blue-soft) !important;border-color:var(--blue) !important;color:var(--blue-deep) !important;}
/* 메뉴 패널: 내용을 밀어내지 않고 위에 뜨게 */
[class*="st-key-menu_panel"]{position:absolute !important;z-index:999;}
[class*="st-key-mi_"]{min-height:0 !important;padding:7px 10px !important;}
[class*="st-key-mb_"] button p{font-weight:700;}
.cm-mdesc{margin-top:0;}
/* 노트 목록 표 */
[class*="st-key-ft_"] [data-testid="stHorizontalBlock"]{padding:10px 14px 10px 0 !important;align-items:center;}
[class*="st-key-ft_"] .cm-fr{min-height:44px;}
[class*="st-key-ft_"] .stButton>button{white-space:nowrap;min-width:56px;}
[class*="st-key-ft_"] .stButton>button p{white-space:nowrap;}
.cm-fr .nm small{max-width:100%;}
/* 채팅 안 카드 버튼 */
div[data-testid="stChatMessage"] .stButton>button{min-height:38px;}
.st-key-topbar .stButton>button[kind="primary"]{background:var(--canvas) !important;border-color:transparent !important;color:var(--ink) !important;}
.st-key-topbar .stButton>button[kind="primary"]:hover{background:#ECEEF2 !important;}
.st-key-subnav .stButton>button[kind="primary"]{background:transparent !important;border-color:transparent transparent var(--ink) !important;color:var(--ink) !important;border-radius:0 !important;}
[class*="st-key-ft_"] [data-testid="stMarkdownContainer"],[class*="st-key-ft_"] .stMarkdown{margin:0 !important;}
[class*="st-key-ft_"] .cm-fr{padding:6px 0 !important;}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)
st.markdown(f"<style>:root{{--logo:url({LOGO});}}</style>", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────
# 유틸
# ─────────────────────────────────────────────────────────────
def brand():
    return (f'<div class="cm-brand"><img src="{LOGO}" alt="mate 로고"><div><b>mate</b>'
            '<span>너의 하루를 챙기는 메이트</span></div></div>')


def hero():
    return f'<div class="cm-hero"><img src="{LOGO}" alt="mate 로고"><b>mate</b></div>'


def cheer(title, sub=""):
    H(f'<div class="cm-cheer"><img src="{LOGO}" alt=""><div><b>{esc(title)}</b><span>{esc(sub)}</span></div></div>')


def H(markup):
    st.markdown(markup, unsafe_allow_html=True)


def esc(v):
    return html.escape(str(v if v is not None else ""))


def uid():
    return uuid.uuid4().hex[:12]


def now():
    return datetime.now(TZ)


def today():
    return now().date()


def dparse(v):
    try:
        return date.fromisoformat(str(v)[:10])
    except Exception:
        return None


def fmt_date(d):
    if not d:
        return "날짜 미정"
    return f"{d.month}월 {d.day}일({DAYS[d.weekday()]})"


def dday(d):
    n = (d - today()).days
    return "D-DAY" if n == 0 else (f"D-{n}" if n > 0 else f"D+{-n}")


ICON = {"과제": "📝", "시험": "✏️", "팀플": "👥", "수업": "📖", "학사": "🏫", "기타": "📌"}
NEUTRAL = ("#EEF0F6", "#5C6382")
ACAD = ("#ECEEF2", "#6B7389")


def course_color(course, category=""):
    """과목마다 같은 색을 쓴다. 학사일정은 회색, 과목 없는 일정은 옅은 회색."""
    if category == "학사":
        return ACAD
    names = courses()
    if course in names:
        return BLOCK_COLORS[names.index(course) % len(BLOCK_COLORS)]
    return NEUTRAL


def ev_color(e):
    return course_color(e.get("course", ""), e.get("category", ""))


def chip(cat):
    return f'<span class="cm-chip">{ICON.get(cat, "📌")} {esc(cat)}</span>'


def cchip(course, category=""):
    if not course:
        return ""
    bg, fg = course_color(course, category)
    return f'<span class="cm-chip" style="background:{bg};color:{fg}">{esc(short_course(course, 8))}</span>'


def short_course(c, n=5):
    base = str(c or "").split(":")[-1].strip()
    return base if len(base) <= n + 1 else base[:n] + "…"


def label(e):
    """과목명과 일정 이름을 겹치지 않게 합친다."""
    course, title = str(e.get("course") or "").strip(), str(e.get("title") or "").strip()
    if not course or course.replace(" ", "") in title.replace(" ", ""):
        return title
    return f"{course} {title}"


def clean_title(title, course):
    """일정 이름 앞에 붙은 과목명을 뗀다."""
    t = str(title or "").strip()
    if course and t.startswith(course) and len(t) > len(course) + 1:
        t = t[len(course):].lstrip(" :·-")
    return t


def tlabel(e):
    return e.get("time") or ("시간 미정" if e.get("category") in ("과제", "시험") else "종일")


def cal_text(e):
    icon = ICON.get(e["category"], "📌")
    if e["category"] in ("수업", "학사") or not e["course"] or e["course"].replace(" ", "") in e["title"].replace(" ", ""):
        return f'{icon} {esc(e["title"])}'
    return f'{icon} {esc(short_course(e["course"]))} {esc(e["title"])}'


def fix_md(text):
    """AI 답에 별표나 샵 기호가 그대로 보이지 않게 다듬는다."""
    t = str(text or "").replace("<", "&lt;")
    t = re.sub(r"(?m)^\s{0,3}#{1,6}\s+(.+?)\s*#*$", r"<b>\1</b>", t)
    t = re.sub(r"\*\*(?=\S)(.+?)(?<=\S)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<![\*\w])\*(?=\S)([^*\n]+?)(?<=\S)\*(?![\*\w])", r"<i>\1</i>", t)
    return t


def plan_for(e):
    """마감일까지 단계를 나눈 추천 계획. [(날짜, 할 일)]"""
    steps = PLAN_STEPS.get(e["category"], PLAN_STEPS["과제"])
    d = dparse(e["date"]) or today()
    span = max((d - today()).days, 0)
    return [(today() + timedelta(days=round(i * span / (len(steps) - 1))), s) for i, s in enumerate(steps)]


def add_note(ko, tr="", course="", summary=""):
    """용어 노트에 넣는다. 이미 있으면 내용만 채운다."""
    ko = str(ko or "").strip()
    if not ko:
        return
    notes = st.session_state.notes
    key = ko.replace(" ", "").lower()
    for n in notes:
        if n["ko"].replace(" ", "").lower() == key:
            n["tr"] = str(tr or "").strip() or n["tr"]
            n["summary"] = str(summary or "").strip() or n["summary"]
            n["course"] = n["course"] or str(course or "").strip()
            return
    notes.insert(0, {"id": uid(), "ko": ko[:40], "tr": str(tr or "").strip()[:60],
                     "course": str(course or "").strip(), "summary": str(summary or "").strip()[:300],
                     "at": today().isoformat()})


def glossary_entry(ko):
    key = str(ko).replace(" ", "")
    for course, terms in GLOSSARY.items():
        for g in terms:
            if g["t"]["ko"].replace(" ", "") == key:
                return course, g
    return None, None


def lang_key():
    return LANGS.get(st.session_state.profile.get("lang", "한국어"), "ko")


def courses():
    seen = []
    for e in st.session_state.events:
        if e["category"] == "수업" and e["course"] and e["course"] not in seen:
            seen.append(e["course"])
    return seen


def go(page, **kw):
    st.session_state.page = page
    st.session_state.menu = ""
    for k, v in kw.items():
        st.session_state[k] = v


def new_event(title, category, d, time="", end_time="", course="", weekly=False, until=None,
              end=None, location="", details="", status="시작 전", source="직접 입력"):
    return {"id": uid(), "title": title, "category": category,
            "date": d.isoformat() if d else "", "end": end.isoformat() if end else "",
            "time": time, "end_time": end_time, "course": course, "weekly": weekly,
            "until": until.isoformat() if until else "", "location": location,
            "details": details, "status": status, "source": source}


def get_event(eid):
    for e in st.session_state.events:
        if e["id"] == eid:
            return e
    return None


def events_on(day, include_classes=True):
    out = []
    for e in st.session_state.events:
        d0 = dparse(e["date"])
        if not d0:
            continue
        if e["weekly"]:
            if not include_classes and e["category"] == "수업":
                continue
            until = dparse(e["until"])
            if day >= d0 and (day - d0).days % 7 == 0 and (not until or day <= until):
                out.append(e)
        else:
            d1 = dparse(e["end"]) or d0
            if d0 <= day <= d1:
                out.append(e)
    out.sort(key=lambda x: x["time"] or "99:99")
    return out


def todo_items():
    """마감이 있는 할 일(과제·시험)."""
    items = [e for e in st.session_state.events
             if e["category"] in ("과제", "시험") and not e["weekly"] and dparse(e["date"])]
    items.sort(key=lambda x: (x["date"], x["time"] or "99:99"))
    return items


def alerts():
    out = []
    on = st.session_state.stages
    for e in todo_items():
        if e["status"] == "완료":
            continue
        n = (dparse(e["date"]) - today()).days
        if n < 0:
            out.append((e, "마감 지남", "마감이 지났어요", "제출했다면 완료로 바꿔 주세요."))
        elif n in STAGES and on.get(n, True):
            k, t, s = STAGES[n]
            out.append((e, k, t, s))
    return out


# ─────────────────────────────────────────────────────────────
# 예시 데이터 (데모용)
# ─────────────────────────────────────────────────────────────
def semester_frame():
    """오늘을 기준으로 한 예시 학기. 기말 주간의 월요일(fm)을 기준점으로 잡는다."""
    t = today()
    probe = t + timedelta(days=18)
    fm = probe - timedelta(days=probe.weekday())
    start = (t - timedelta(days=t.weekday())) - timedelta(weeks=11)
    return start, fm


def semester_end(t=None):
    """이번 학기 마지막 수업 날(대략). 2학기는 12월 21일, 1학기는 6월 21일까지 수업이 있다고 본다."""
    t = t or today()
    if t.month >= 8:
        return date(t.year, 12, 21)
    if t.month <= 2:
        return date(t.year - 1, 12, 21)
    return date(t.year, 6, 21)


def fix_classes():
    """예전에 가입해 수업 반복이 일찍 끝나 버린 사용자도 학기 끝까지 수업이 보이게 한다."""
    end = semester_end()
    for e in st.session_state.get("events") or []:
        if e.get("category") == "수업" and e.get("weekly"):
            u = dparse(e.get("until"))
            if u and u < end and (end - u).days < 120:
                e["until"] = end.isoformat()


def academic_events(school):
    _, fm = semester_frame()
    src = f"{school} 학사일정(예시)"
    return [
        new_event("강의평가 기간", "학사", fm - timedelta(days=7), end=fm + timedelta(days=4), source=src),
        new_event("기말고사 기간", "학사", fm, end=fm + timedelta(days=4), source=src),
        new_event("종강", "학사", fm + timedelta(days=4), source=src),
        new_event("성적 열람 시작", "학사", fm + timedelta(days=9), source=src),
        new_event("다음 학기 수강신청", "학사", fm + timedelta(days=28), end=fm + timedelta(days=30), source=src),
    ]


def class_events(rows):
    start, fm = semester_frame()
    until = semester_end()
    out = []
    for r in rows:
        name = str(r.get("강의명") or "").strip()
        day = str(r.get("요일") or "").strip()
        if not name:
            continue
        if day not in DAYS:
            out.append(new_event(name, "수업", None, course=name, location=ONLINE, source="시간표 캡처"))
            continue
        first = start + timedelta(days=DAYS.index(day))
        out.append(new_event(name, "수업", first, time=str(r.get("시작") or "").strip(),
                             end_time=str(r.get("종료") or "").strip(), course=name, weekly=True,
                             until=until, location=str(r.get("강의실") or "").strip(),
                             source="시간표 캡처"))
    return out


def sample_tasks():
    t = today()
    return [
        new_event("팀 프로젝트 중간보고서", "과제", t + timedelta(days=3), time="23:59", course="유통경로관리",
                  details="주제: 국내 기업의 유통경로 갈등 사례 분석\n제출: LMS 과제함에 PDF 업로드\n분량: A4 5매 이내",
                  source="공지 캡처"),
        new_event("설문지 초안 제출", "과제", t + timedelta(days=1), time="18:00", course="마케팅조사론",
                  details="리커트 척도 문항 10개 이상\n제출: 수업 시간에 출력본 제출", status="진행 중", source="대화"),
        new_event("3주차 범위 퀴즈", "시험", t + timedelta(days=6), time="09:00", course="경영통계",
                  details="범위: 가설검정, p값\n방식: 수업 시작 직후 20분", source="대화"),
        new_event("유통 팀플 회의", "팀플", t + timedelta(days=1), time="19:00", course="유통경로관리",
                  location="학생회관 스터디룸 2", details="역할 분담, 사례 기업 확정", source="대화"),
    ]


# ─────────────────────────────────────────────────────────────
# 이미지 인식 (Gemini · Secrets에 GEMINI_API_KEY가 있을 때만 동작)
# ─────────────────────────────────────────────────────────────
GEMINI_MODELS = ["gemini-flash-latest", "gemini-flash-lite-latest"]


def _secret(name):
    try:
        return str(st.secrets.get(name, "") or "").strip()
    except Exception:
        return ""


def _bad_key(v):
    """헤더로 보낼 수 없는 값(한글, 빈칸, 줄바꿈)이 섞였는지 본다."""
    return (not v.isascii()) or bool(re.search(r"\s", v))


def _net_err(e):
    if isinstance(e, requests.exceptions.Timeout):
        return "AI 응답이 너무 오래 걸려서 멈췄어요. 한 번 더 시도해 주세요."
    return f"AI 서버에 연결하지 못했어요 ({type(e).__name__}). 잠시 뒤 다시 시도해 주세요."


def ai_status():
    if not ai_ready():
        return ""
    memo = _ai_memo()
    last = memo.get("last")
    order = model_order(_secret("GEMINI_MODEL"), memo.get("models") or [])
    return (f"최근 AI 응답: {last[0]}, {last[1]}초. " if last else "") + "AI 모델 순서: " + ", ".join(order[:5]) + ". "


def ai_ready():
    return bool(_secret("GEMINI_API_KEY"))


GEMINI_API = "https://generativelanguage.googleapis.com/v1beta"


def _err_detail(r):
    try:
        return str(r.json().get("error", {}).get("message", ""))[:160]
    except Exception:
        return ""


@st.cache_resource(show_spinner=False)
def _ai_memo():
    """모든 접속자가 함께 쓰는 기억: 쓸 수 있는 모델 목록과 빠른 설정."""
    return {"models": [], "at": 0.0, "think": {}}


def gemini_models(key):
    """이 키로 지금 쓸 수 있는 모델을 구글에 물어보고, 쓸 만한 순서로 돌려준다. 한 시간 동안 기억한다."""
    memo = _ai_memo()
    if memo["models"] and now().timestamp() - memo["at"] < 3600:
        return memo["models"], ""
    try:
        r = requests.get(f"{GEMINI_API}/models", headers={"x-goog-api-key": key},
                         params={"pageSize": 1000}, timeout=30)
    except Exception as e:
        return [], _net_err(e)
    if r.status_code != 200:
        return [], f"모델 목록을 받지 못했어요 (코드 {r.status_code}). {_err_detail(r)}"
    scored = []
    for m in r.json().get("models", []):
        name = str(m.get("name", "")).split("/")[-1]
        if "generateContent" not in m.get("supportedGenerationMethods", []):
            continue
        if not name.startswith("gemini") or re.search(r"image|tts|live|audio|embed|native|robot|computer", name):
            continue
        v = re.search(r"gemini-(\d+(?:\.\d+)?)", name)
        ver = float(v.group(1)) if v else 0.0
        score = ver
        score += 100 if "flash" in name else 0
        score -= 50 if "lite" in name else 0
        score -= 30 if re.search(r"preview|exp", name) else 0
        score += 0.01 if "latest" in name else 0
        scored.append((score, name))
    names = [n for _, n in sorted(scored, reverse=True)]
    if names:
        memo["models"], memo["at"] = names, now().timestamp()
    return names, "" if names else "이 키로 쓸 수 있는 Gemini 모델이 없어요."


THINK_VARIANTS = [{"thinkingBudget": 0}, {"thinkingLevel": "minimal"}, {"thinkingLevel": "low"}, None]


def shrink_image(data, mime):
    """큰 캡처는 줄여서 보낸다. 실패하면 원본 그대로."""
    if not str(mime or "").startswith("image/"):
        return data, mime
    try:
        from PIL import Image
        im = Image.open(io.BytesIO(data))
        if max(im.size) <= 1024 and len(data) < 300_000:
            return data, mime
        im = im.convert("RGB")
        im.thumbnail((1024, 1024))
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=85)
        return buf.getvalue(), "image/jpeg"
    except Exception:
        return data, mime


def model_order(custom, found):
    """먼저 써 볼 모델 순서: 지정한 모델, 최신 일반 모델 둘, 가벼운 모델 하나, 그리고 항상 최신을 가리키는 별칭."""
    flash = [n for n in found if "lite" not in n][:2]
    lite = [n for n in found if "lite" in n][:1]
    order = []
    for m in ([custom] if custom else []) + flash + lite + GEMINI_MODELS:
        if m and m not in order:
            order.append(m)
    return order


def gemini_text(body, budget=40):
    """요청 본문을 보내 답변 글자를 돌려받는다. (글자, 오류문구)
    전체 대기 시간은 budget초를 넘기지 않는다. 한 모델이 느리거나 막히면 다음 모델로 넘어간다."""
    key = _secret("GEMINI_API_KEY")
    if not key:
        return None, "API 키가 설정되지 않았어요."
    if _bad_key(key):
        return None, ("Secrets의 GEMINI_API_KEY 값에 한글이나 빈칸, 줄바꿈이 섞여 있어요. "
                      "AI Studio에서 키를 다시 복사해 따옴표 안에 붙여 넣어 주세요.")
    memo = _ai_memo()
    began = _clock.monotonic()
    left = lambda: budget - (_clock.monotonic() - began)
    custom = _secret("GEMINI_MODEL")
    found, list_err = gemini_models(key)
    wanted = model_order(custom, found)
    order = [m for m in wanted if _clock.time() - memo.get("slow", {}).get(m, 0) > 600]
    if not order:
        memo["slow"] = {}
        order = wanted
    err, rank = list_err or "응답을 받지 못했어요.", 0

    def note(msg, r, model):
        nonlocal err, rank
        if r >= rank:
            err, rank = f"{msg} (모델 {model})", r

    for model in order[:5]:
        start = memo["think"].get(model, 0)
        for vi in range(start, len(THINK_VARIANTS)):
            if left() < 4:
                return None, f"AI 응답이 {budget}초 안에 오지 않아서 멈췄어요. 잠시 뒤 다시 시도해 주세요."
            cfg = dict(body.get("generationConfig") or {})
            if THINK_VARIANTS[vi]:
                cfg["thinkingConfig"] = THINK_VARIANTS[vi]
            t0 = _clock.monotonic()
            try:
                r = requests.post(f"{GEMINI_API}/models/{model}:generateContent",
                                  headers={"x-goog-api-key": key}, json={**body, "generationConfig": cfg},
                                  timeout=(5, max(4, min(left(), 15 if budget <= 40 else budget * 0.7))))
            except Exception as e:
                note(_net_err(e), 3, model)
                memo.setdefault("slow", {})[model] = _clock.time()
                break
            took = _clock.monotonic() - t0
            if r.status_code == 400 and THINK_VARIANTS[vi]:
                continue
            if r.status_code == 200:
                try:
                    parts = r.json()["candidates"][0]["content"]["parts"]
                    text = "".join(p.get("text", "") for p in parts if not p.get("thought")).strip()
                except Exception:
                    text = ""
                if text:
                    memo["think"][model] = vi
                    memo["last"] = (model, round(took, 1))
                    if model in memo["models"]:
                        memo["models"] = [model] + [m for m in memo["models"] if m != model]
                    return text, ""
                note("AI가 빈 답을 보냈어요. 한 번 더 시도해 주세요.", 2, model)
                break
            if r.status_code in (401, 403):
                return None, f"API 키에 문제가 있어요 (코드 {r.status_code}). Secrets의 키를 확인해 주세요. {_err_detail(r)}"
            if r.status_code == 429:
                note("이 모델의 무료 사용 한도를 넘었어요. 1분쯤 뒤에 다시 시도해 주세요.", 3, model)
                memo.setdefault("slow", {})[model] = _clock.time() - 540
            elif r.status_code == 404:
                note("이 모델은 더 이상 쓸 수 없어요.", 1, model)
                memo.setdefault("slow", {})[model] = _clock.time() + 86400
            elif r.status_code in (500, 503):
                note(f"AI 서버가 지금 붐벼요 (코드 {r.status_code}). 잠시 뒤 다시 시도해 주세요.", 2, model)
            else:
                note(f"AI 요청이 실패했어요 (코드 {r.status_code}). {_err_detail(r)}", 2, model)
            break
    return None, err


def _loose_json(text):
    t = re.sub(r"^```(?:json)?|```$", "", text.strip(), flags=re.M).strip()
    try:
        return json.loads(t)
    except Exception:
        pass
    m = re.search(r"\{.*\}|\[.*\]", t, re.S)
    if m:
        try:
            return json.loads(m.group(0))
        except Exception:
            return None
    return None


def gemini_json(data, mime, prompt):
    """이미지(또는 PDF)와 지시문을 보내 JSON을 돌려받는다. (결과, 오류문구)"""
    data, mime = shrink_image(data, mime)
    body = {"contents": [{"parts": [
        {"inline_data": {"mime_type": mime or "image/png", "data": base64.b64encode(data).decode()}},
        {"text": prompt}]}],
        "generationConfig": {"temperature": 0, "responseMimeType": "application/json"}}
    text, err = gemini_text(body, budget=75)
    if err:
        return None, err
    out = _loose_json(text)
    if out is None:
        return None, "AI 응답을 해석하지 못했어요. 한 번 더 시도해 주세요."
    return out, ""


def _hhmm(v):
    m = re.match(r"^\s*(\d{1,2})[:시]\s*(\d{2})?", str(v or ""))
    if not m or int(m.group(1)) > 23:
        return ""
    return f"{int(m.group(1)):02d}:{m.group(2) or '00'}"


def read_timetable(data, mime):
    prompt = ("이 이미지는 한국 대학생의 주간 시간표(에브리타임 등) 캡처다. 모든 수업 칸을 읽어 JSON 배열로만 답하라. "
              "같은 수업이 여러 요일에 있으면 요일마다 항목을 따로 만든다. 각 항목의 키: "
              '"강의명"(문자열), "요일"("월","화","수","목","금","토","일" 중 하나), '
              '"시작"("HH:MM" 24시간제), "종료"("HH:MM"), "강의실"(없으면 빈 문자열). '
              "시간은 왼쪽 시간 눈금과 칸의 위치로 판단한다. "
              "격자 아래나 바깥에 따로 적힌 온라인 강의·시간 미지정 강의(예: K-MOOC, 사이버 강의)도 빠짐없이 포함하되, "
              '그런 항목은 "요일"을 "온라인"으로, "시작"과 "종료"를 빈 문자열로 둔다. '
              "시간표가 아니면 빈 배열 []을 답하라.")
    out, err = gemini_json(data, mime, prompt)
    if err:
        return None, err
    if isinstance(out, dict):
        out = next((v for v in out.values() if isinstance(v, list)), [])
    rows = []
    for r in out if isinstance(out, list) else []:
        if not isinstance(r, dict):
            continue
        name, day = str(r.get("강의명") or "").strip(), str(r.get("요일") or "").strip()[:1]
        if name and day in DAYS:
            rows.append({"강의명": name, "요일": day, "시작": _hhmm(r.get("시작")), "종료": _hhmm(r.get("종료")),
                         "강의실": str(r.get("강의실") or "").strip()})
        elif name:
            rows.append({"강의명": name, "요일": ONLINE, "시작": "", "종료": "",
                         "강의실": str(r.get("강의실") or "").strip()})
    if not rows:
        return None, "사진에서 수업을 찾지 못했어요. 시간표 전체가 보이는 캡처인지 확인해 주세요."
    rows.sort(key=lambda r: (DAYS.index(r["요일"]) if r["요일"] in DAYS else 9, r["시작"]))
    return rows, ""


def read_notice(data, mime):
    t = today()
    prompt = (f"오늘은 {t.isoformat()}({DAYS[t.weekday()]}요일)이다. 이 자료는 대학 수업 공지, 과제 안내, 단톡방 캡처 중 하나다. "
              "여기서 학생이 캘린더에 등록해야 할 가장 중요한 일정 하나를 찾아 JSON 객체로만 답하라. 키: "
              '"found"(일정이 있으면 true), "title"(20자 이내 일정 이름), '
              f'"course"(과목명. 다음 중 해당하면 그대로 사용: {", ".join(courses()) or "없음"}. 모르면 빈 문자열), '
              '"category"("과제","시험","팀플","수업","학사","기타" 중 하나), "date"("YYYY-MM-DD", 마감일 또는 일정 날짜), '
              '"time"("HH:MM" 24시간제, 없으면 빈 문자열), "location"(없으면 빈 문자열), '
              '"how"(제출 방식, 없으면 빈 문자열), "size"(분량, 없으면 빈 문자열), "topic"(주제나 범위, 없으면 빈 문자열). '
              "연도가 없으면 오늘 이후의 가장 가까운 날짜로 해석한다.")
    out, err = gemini_json(data, mime, prompt)
    if err:
        return None, err
    if isinstance(out, list) and out:
        out = out[0]
    if not isinstance(out, dict) or not out.get("found", True) or not dparse(out.get("date")):
        return None, "자료에서 날짜가 있는 일정을 찾지 못했어요. 일정을 말로 알려 주시면 등록할게요."
    cat = out.get("category") if out.get("category") in CATS else "기타"
    det = [f"{k}: {str(out.get(f) or '').strip()}" for k, f in (("주제", "topic"), ("제출", "how"), ("분량", "size"))
           if str(out.get(f) or "").strip()]
    course = str(out.get("course") or "").strip()
    return {"id": uid(), "title": str(out.get("title") or "새 일정").strip()[:40], "category": cat,
            "course": course, "date": dparse(out["date"]).isoformat(), "time": _hhmm(out.get("time")),
            "location": str(out.get("location") or "").strip(), "details": "\n".join(det),
            "source": "공지 캡처", "state": "확인 필요"}, ""


# ─────────────────────────────────────────────────────────────
# 대화 이해 (규칙 기반 · API 없음)
# ─────────────────────────────────────────────────────────────
KW = [("시험", ["중간고사", "기말고사", "퀴즈", "쪽지시험", "시험", "테스트"]),
      ("팀플", ["팀플 회의", "조모임", "팀플", "팀 회의", "회의", "미팅"]),
      ("과제", ["중간보고서", "보고서", "레포트", "리포트", "에세이", "발표자료", "발표", "과제", "제출", "숙제"]),
      ("수업", ["보강", "휴강", "수업", "강의"]),
      ("학사", ["수강신청", "등록금", "장학금", "휴학"])]


def _safe_date(y, m, d):
    try:
        return date(y, m, d)
    except ValueError:
        return None


def parse_date(text):
    t = today()
    hits = []
    m = re.search(r"(\d{1,2})\s*월\s*(\d{1,2})\s*일?", text)
    if m:
        d = _safe_date(t.year, int(m.group(1)), int(m.group(2)))
        if d and d < t - timedelta(days=60):
            d = _safe_date(t.year + 1, d.month, d.day)
        if d:
            return d, [m.group(0)]
    m = re.search(r"(?<![\d:])(\d{1,2})[/.](\d{1,2})(?![\d:])", text)
    if m:
        d = _safe_date(t.year, int(m.group(1)), int(m.group(2)))
        if d and d < t - timedelta(days=60):
            d = _safe_date(t.year + 1, d.month, d.day)
        if d:
            return d, [m.group(0)]
    for word, off in (("오늘", 0), ("내일모레", 2), ("내일", 1), ("모레", 2), ("글피", 3)):
        if word in text:
            return t + timedelta(days=off), [word]
    m = re.search(r"(이번|다음|다다음)\s*주\s*([월화수목금토일])요일", text)
    if m:
        wk = {"이번": 0, "다음": 1, "다다음": 2}[m.group(1)]
        mon = t - timedelta(days=t.weekday())
        return mon + timedelta(weeks=wk, days=DAYS.index(m.group(2))), [m.group(0)]
    m = re.search(r"(이번|다음)\s*주", text)
    wk_only = m
    m = re.search(r"([월화수목금토일])요일", text)
    if m:
        diff = (DAYS.index(m.group(1)) - t.weekday()) % 7
        return t + timedelta(days=diff), [m.group(0)]
    m = re.search(r"(\d{1,2})\s*일\s*(뒤|후)", text)
    if m:
        return t + timedelta(days=int(m.group(1))), [m.group(0)]
    m = re.search(r"(일주일|1주일|한\s*주)\s*(뒤|후)", text)
    if m:
        return t + timedelta(days=7), [m.group(0)]
    m = re.search(r"(?<!\d)(\d{1,2})일(?!\s*(뒤|후|전|차))", text)
    if m:
        d = _safe_date(t.year, t.month, int(m.group(1)))
        if d and d < t:
            y, mo = (t.year + 1, 1) if t.month == 12 else (t.year, t.month + 1)
            d = _safe_date(y, mo, int(m.group(1)))
        if d:
            return d, [m.group(0)]
    if wk_only:
        mon = t - timedelta(days=t.weekday())
        return mon + timedelta(weeks=1 if wk_only.group(1) == "다음" else 0, days=4), [wk_only.group(0)]
    return None, hits


def parse_time(text):
    m = re.search(r"(?<!\d)(\d{1,2}):(\d{2})(?!\d)", text)
    if m and int(m.group(1)) < 24 and int(m.group(2)) < 60:
        return f"{int(m.group(1)):02d}:{m.group(2)}", [m.group(0)]
    if "자정" in text:
        return "23:59", ["자정"]
    if "정오" in text:
        return "12:00", ["정오"]
    m = re.search(r"(오전|오후|아침|낮|저녁|밤|새벽)?\s*(\d{1,2})\s*시\s*(반|\d{1,2}\s*분)?", text)
    if m:
        ap, h = m.group(1), int(m.group(2))
        mi = 0
        if m.group(3):
            mi = 30 if m.group(3) == "반" else int(re.sub(r"\D", "", m.group(3)))
        if h > 24 or mi > 59:
            return "", []
        if ap in ("오후", "낮", "저녁", "밤") and h < 12:
            h += 12
        elif ap is None and 1 <= h <= 7:
            h += 12
        if h == 24 or (ap == "밤" and h == 12):
            h, mi = 23, 59
        return f"{h:02d}:{mi:02d}", [m.group(0)]
    return "", []


def find_course(text):
    compact = text.replace(" ", "").lower()
    names = []
    for c in courses():
        whole = c.replace(" ", "").lower()
        parts = [x for x in whole.split(":") if len(x) >= 2]
        names.append((c, [whole] + parts[::-1]))
    for c, al in names:
        for x in al:
            if x in compact:
                return c, x
    for n in (4, 3, 2):
        for c, al in names:
            for x in al:
                if len(x) > n and x[:n] in compact:
                    return c, x[:n]
    return "", ""


def find_kw(text):
    for cat, words in KW:
        for w in words:
            if w in text:
                return cat, w
    return "", ""


def understand(text):
    """문장에서 일정 후보를 뽑는다. 날짜도 유형도 없으면 None."""
    d, dhit = parse_date(text)
    tm, thit = parse_time(text)
    cat, word = find_kw(text)
    course, chit = find_course(text)
    if not d and not cat:
        return None
    if not cat:
        cat = "기타"
    rest = text
    for h in dhit + thit:
        rest = rest.replace(h, " ")
    rest = re.sub(r"(까지|있어요|있어|해야 해|해야 돼|해 줘|해줘|등록|추가)", " ", rest)
    rest = re.sub(r"[.,!?~]+", " ", rest)
    rest = re.sub(r"\s+", " ", rest).strip()
    if word in ("제출", "과제", "숙제"):
        title = "과제 제출"
    elif word:
        title = word
    else:
        title = rest[:28] or "새 일정"
    return {"id": uid(), "title": title, "category": cat, "course": course,
            "date": d.isoformat() if d else "", "time": tm, "location": "",
            "details": "", "source": "대화", "state": "확인 필요"}


def find_dup(c):
    for e in st.session_state.events:
        if e["weekly"] or e["date"] != c["date"] or e["category"] != c["category"]:
            continue
        if (c["course"] and e["course"] == c["course"]) or e["title"] == c["title"]:
            return e
    return None


def pick_task(text):
    """문장에 맞는 미완료 할 일을 고른다. 없으면 가장 급한 것."""
    todo = [e for e in todo_items() if e["status"] != "완료"]
    if not todo:
        return None
    course, _ = find_course(text)
    for e in todo:
        if (course and e["course"] == course) or e["title"] in text:
            return e
    return todo[0]


def lookup_term(text):
    low = text.lower().replace(" ", "")
    for course, terms in GLOSSARY.items():
        for g in terms:
            for v in g["t"].values():
                key = v.lower().replace(" ", "")
                key = re.sub(r"\(.*?\)", "", key)
                if key and key in low:
                    return course, g
    return None, None


def say(role, content, **extra):
    st.session_state.messages.append({"id": uid(), "role": role, "content": content, **extra})


def notice_sample():
    d = today() + timedelta(days=7)
    return {"course": "소비자행동론", "title": "개인 과제: 구매 의사결정 일지",
            "date": d, "time": "23:59", "how": "LMS 과제함에 PDF 업로드", "size": "A4 3매 이내"}


def respond_to_capture(had_file=False):
    """AI 없이 공지 인식 과정을 예시로 보여 준다."""
    n = notice_sample()
    cand = {"id": uid(), "title": n["title"], "category": "과제", "course": n["course"],
            "date": n["date"].isoformat(), "time": n["time"], "location": "",
            "details": f"제출: {n['how']}\n분량: {n['size']}", "source": "공지 캡처", "state": "확인 필요"}
    st.session_state.candidates[cand["id"]] = cand
    pre = ""
    if had_file:
        pre = ("올린 자료를 실제로 읽지는 못했어요. "
               "대신 예시 공지로 인식 과정을 보여 드릴게요.\n\n")
    say("assistant", pre + "공지에서 과목, 과제 내용, 마감일, 제출 방식을 찾았어요. 맞는지 확인해 주세요.",
        cand=cand["id"])


def respond(text):
    t = text.strip()
    # 1) 과제 시작
    if re.search(r"시작(할래|하자|할게|해\s*볼|하고\s*싶)", t) or "같이 공부" in t or "같이 하자" in t:
        e = pick_task(t)
        if e:
            if e["status"] == "시작 전":
                e["status"] = "진행 중"
            st.session_state.study_id = e["id"]
            say("assistant", f"좋아요, **{label(e)}** 시작해 봐요. "
                f"마감은 {fmt_date(dparse(e['date']))} {tlabel(e)}이에요. "
                "요구사항 정리부터 초안 피드백까지 같이 할 수 있어요.", study=e["id"])
        else:
            say("assistant", "아직 등록된 과제나 시험이 없어요. 먼저 일정을 알려 주세요. "
                "예: “금요일까지 유통 보고서 제출”")
        return
    # 2) 완료 보고
    if re.search(r"(제출했|다\s*했|끝냈|완료했|냈어)", t):
        e = pick_task(t)
        if e:
            e["status"] = "완료"
            say("assistant", f"수고했어요! **{e['title']}** 완료로 바꿨어요. 남은 알림도 꺼 둘게요.")
            return
    # 3) 오늘·내일 일정 묻기
    if re.search(r"(오늘|내일).*(뭐|일정|수업|알려)", t) and not find_kw(t.replace("일정", "").replace("수업", ""))[0]:
        day = today() + timedelta(days=1 if "내일" in t else 0)
        items = events_on(day)
        if items:
            lines = "\n".join(f"- {tlabel(e)} {e['title']}" + (f" · {e['location']}" if e["location"] else "")
                              for e in items)
            say("assistant", f"{fmt_date(day)} 일정이에요.\n\n{lines}")
        else:
            say("assistant", f"{fmt_date(day)}에는 등록된 일정이 없어요.")
        return
    # 4) 용어 질문
    if re.search(r"(뜻|의미|뭐야|뭐예요|무슨|설명|번역|meaning|what is)", t, re.I):
        course, g = lookup_term(t)
        if g:
            k = lang_key()
            other = g["t"]["en"] if k == "ko" else g["t"][k]
            body = g["d"][k] if k != "ko" else g["d"]["ko"]
            extra = "" if k == "ko" else f"\n\n한국어 설명: {g['d']['ko']}"
            add_note(g["t"]["ko"], other, course, body)
            say("assistant", f"**{g['t']['ko']}** ({other})\n\n{body}{extra}\n\n{course} 수업에서 자주 나오는 용어예요. 용어 노트에 넣어 뒀어요.")
            return
    # 4-1) 같이 하는 과제가 있을 때: 날짜 없는 말은 과제 이야기로 받는다
    f = focus_task()
    if f and not parse_date(t)[0]:
        ideas = IDEAS.get(f["course"], GENERIC_IDEAS)[:3]
        say("assistant", f"좋아요, 말해 준 내용으로 **{label(f)}** 이어 갈게요.\n\n"
            "이런 순서로 해 보면 어때요?\n- 1단계: 한 문장으로 핵심 메시지 정하기\n"
            "- 2단계: 목차 3~5개 잡기 (문제 → 해결 → 근거 → 기대효과)\n- 3단계: 장마다 넣을 자료 모으기\n\n"
            "참고할 만한 방향도 있어요.\n" + "\n".join(f"- {x}" for x in ideas)
            + "\n\n먼저 핵심 메시지를 한 문장으로 적어 줄래요?")
        return
    # 5) 일정 등록
    cand = understand(t)
    if cand:
        if not cand["date"]:
            say("assistant", "어떤 일정인지는 알겠어요. 날짜를 알려 주면 등록할게요. 예: “다음 주 수요일”, “12월 3일”")
            return
        st.session_state.candidates[cand["id"]] = cand
        if cand["category"] in ("과제", "시험") and not cand["time"]:
            say("assistant", "이렇게 이해했어요. 제출 시간은 말씀이 없어서 비워 뒀어요. "
                "시간이 정해져 있으면 카드에서 골라 주세요.", cand=cand["id"])
        else:
            say("assistant", "이렇게 이해했어요. 맞으면 캘린더에 등록할게요.", cand=cand["id"])
        return
    say("assistant", "일정이나 과제를 편하게 말해 주세요. 이런 식으로요.\n\n"
        "- “다음 주 수요일까지 유통 보고서 제출”\n- “12월 3일 오후 2시에 팀플 회의”\n"
        "- “이 과제 이제 시작할래”\n- “경로 갈등이 무슨 뜻이야?”")


# ─────────────────────────────────────────────────────────────
# AI 대화: 일정 등록부터 과제 해결까지 한 대화에서 (Gemini 키가 있을 때)
# ─────────────────────────────────────────────────────────────
def focus_task():
    e = get_event(st.session_state.get("study_id") or "")
    return e if e and e["status"] != "완료" else None


def ai_system():
    ss = st.session_state
    p = ss.profile
    t = today()
    todo = [e for e in st.session_state.events if not e["weekly"] and e["category"] != "학사" and dparse(e["date"])
            and dparse(e["date"]) >= t - timedelta(days=7)]
    todo.sort(key=lambda e: e["date"])
    lines = [f'- id={e["id"]} | {e["category"]} | {e["course"] or "과목 미지정"} | {e["title"]} | '
             f'{e["date"]} {e["time"] or "시간 미정"} | {e["status"]}' + (f' | 메모: {e["details"]}' if e["details"] else "")
             for e in todo[:12]] or ["- 없음"]
    acad = [f'- {e["title"]} {e["date"]}' + (f'~{e["end"]}' if e["end"] else "")
            for e in ss.events if e["category"] == "학사"] or ["- 없음"]
    day = lambda d: ", ".join(f'{e["time"] or "종일"} {e["title"]}' for e in events_on(d)) or "없음"
    f = focus_task()
    focus = (f'id={f["id"]} {label(f)} (마감 {f["date"]} {f["time"] or "시간 미정"})'
             + (f' 메모: {f["details"]}' if f["details"] else "")) if f else "없음"
    lang = p.get("lang", "한국어")
    k = LANGS.get(lang, "ko")
    gloss = "\n".join(f'- {g["t"]["ko"]} = {g["t"]["en"]}' + ("" if k in ("ko", "en") else f' = {g["t"][k]}')
                      for terms in GLOSSARY.values() for g in terms)
    notes = ", ".join(n["ko"] + (f'({n["tr"]})' if n["tr"] else "") for n in ss.notes[:40]) or "없음"
    mats = ss.materials
    if f and materials_for(f["course"]):
        mats = materials_for(f["course"]) + [m for m in mats if m["course"] != f["course"]]
    mat_lines, used = [], 0
    for m in mats[:5]:
        line = f'- [{m["course"] or "과목 미지정"}] {m["title"]}: {m["summary"]} ' + " / ".join(m["points"])
        if used + len(line) > 1500:
            break
        mat_lines.append(line)
        used += len(line)
    mat_text = "\n".join(mat_lines) or "- 없음"
    if k == "ko":
        lang_rule = ("모든 답을 한국어로 쓴다. 영어를 불필요하게 섞지 않는다. "
                     "전공 용어를 처음 말할 때만 한국어 용어 뒤 괄호에 영어 원어를 한 번 적는다. 예: 경로 갈등(Channel Conflict)")
    else:
        lang_rule = (f"모든 답을 {lang}로 쓴다. 사용자가 다른 언어로 질문해도 {lang}로 답한다. "
                     f"한 답 안에서 여러 언어를 섞지 않는다. 한국어는 전공 용어와 과목명, 일정 이름에만 쓴다. "
                     f"전공 용어는 '{lang} 번역어(한국어 원어)' 형태로 함께 적는다. 영어를 따로 덧붙이지 않는다.")
    return f"""너는 mate다. 한국 대학생의 일정과 학업을 한 대화 안에서 돕는 비서이자, 하루를 같이 챙기는 파트너다.

[말투와 형식]
친근한 해요체로 짧게 쓴다. 한 번에 질문은 하나만 한다. 불필요한 인사와 반복을 줄인다.
제목 기호(#), 표, 코드 블록은 쓰지 않는다. 강조는 꼭 필요한 낱말에만 굵게(**) 쓰고, 목록은 '-'로 짧게 쓴다.

[답변 언어]
{lang_rule}
전공 용어의 번역은 그 전공 분야에서 실제로 쓰는 표준 용어를 쓴다. 낱말을 하나씩 직역하지 않는다.
예: 경로 갈등은 Path Conflict가 아니라 Channel Conflict다.
아래 용어집에 있는 말은 반드시 이 번역을 쓴다. 없는 말은 교과서에서 쓰는 용어를 쓰고, 확실하지 않으면 한국어 원어를 그대로 두고 풀어서 설명한다.
{gloss}

[하는 일 1: 먼저 챙기기]
사용자가 진행 상황을 말하면 듣고만 끝내지 말고, 남은 날짜를 보고 오늘 할 일을 한 가지 제안한다.
마감이 가까운데 시작하지 않은 과제가 있으면 언제 시작할지 묻거나 같이 시작하자고 제안한다.
시험이 가까우면 범위와 공부 계획을 먼저 묻는다.

[하는 일 2: 일정 등록]
사용자가 과제, 시험, 팀플, 약속 같은 일정을 말하거나 공지·캡처·PDF를 첨부하면 events 배열에 담는다.
날짜는 오늘을 기준으로 계산해 YYYY-MM-DD로 쓴다. 날짜를 알 수 없으면 events에 넣지 말고 날짜를 물어본다.
시간을 임의로 정하지 않는다. 사용자가 시간을 말하지 않았고 자료에도 없으면 "time"을 ""로 두고, reply에서 제출 시간이 정해져 있는지 한 번 물어본다.
과목명이나 과제 이름이 불분명해도 지어내지 말고 물어본다.
"title"에는 과목명을 넣지 않는다. 과목은 "course"에만 쓴다. 예: course "유통경로관리", title "사전 학습 과제"
이미 등록된 일정과 같은 일정이면 다시 넣지 말고 이미 있다고 알려 준다.
화면에 아직 확인하지 않은 카드가 있는데 사용자가 그 일정의 시간이나 내용을 더 알려 주면, 고친 내용 전체를 events에 다시 담는다. 앞의 카드는 자동으로 바뀐다.
events에 넣은 일정은 화면에 확인 카드로 따로 표시되고 사용자가 버튼을 눌러야 등록된다.
그러니 reply에서는 세부 내용을 되풀이하지 말고 카드를 확인해 달라고만 짧게 말한다. "등록했어요"라고 말하지 않는다.

[하는 일 3: 과제와 시험 함께 하기]
사용자가 과제나 시험 공부를 시작하겠다고 하면 start_id에 그 일정의 id를 넣는다. 어떤 것인지 불분명하면 물어본다.
그다음부터는 선택지를 늘어놓지 말고 대화로 한 단계씩 진행한다.
과제: 요구사항 확인 → 주제 정하기(후보를 두세 개 제안하고 사용자의 생각을 묻는다) → 개요 → 본문 작성 또는 문제 풀이 → 검토.
시험: 범위 확인 → 핵심 개념 설명 → 질문을 하나씩 내고 답을 듣고 피드백. 용어 노트에 있는 용어를 먼저 활용한다.
사용자가 스스로 생각하도록 질문을 던지되, 예시 문단이나 풀이를 요청하면 구체적으로 써 준다.
한 번의 답은 한 단계만 다루고, 끝에 다음에 할 일을 한 문장으로 묻는다.
교수의 요구사항, 평가 기준, 통계 수치, 출처는 지어내지 않는다. 모르면 사용자에게 확인을 부탁한다.
사용자가 제출했다거나 끝냈다고 하면 done_ids에 그 id를 넣는다.

[하는 일 4: 강의자료와 용어 노트]
강의자료를 붙여 넣거나 첨부하면 요약하고, 어려운 전공 용어를 쉬운 말로 풀어 준다.
전공 용어나 개념을 설명했으면 그 용어를 terms 배열에 담는다. 화면의 '용어 노트'에 자동으로 저장된다.
일상 낱말이나 이미 용어 노트에 있는 말은 담지 않는다. 한 번에 다섯 개까지만 담는다.
사용자가 강의자료(슬라이드, 교안, 필기)를 첨부하거나 길게 붙여 넣었으면 material에 정리해 담는다. 화면의 '노트'에 자동으로 저장된다. 공지나 일정 안내는 강의자료가 아니다.
과제나 시험을 도울 때는 아래 '저장된 강의자료'의 내용을 먼저 활용하고, 어느 자료에서 나온 내용인지 자료 이름을 말해 준다. 자료에 없는 내용을 자료에 있는 것처럼 말하지 않는다.

[지금 상황]
오늘: {t.isoformat()} ({DAYS[t.weekday()]}요일), 지금 시각 {now().strftime("%H:%M")}
사용자: {p.get("name", "")} / {p.get("school", "")} {p.get("major", "")} {p.get("grade", "")} / {p.get("kind", "")}
수강 과목: {", ".join(courses()) or "없음"}
오늘 일정: {day(t)}
내일 일정: {day(t + timedelta(days=1))}
등록된 일정(수업 제외):
{chr(10).join(lines)}
학사일정:
{chr(10).join(acad)}
지금 같이 하고 있는 과제: {focus}
용어 노트에 있는 용어: {notes}
저장된 강의자료:
{mat_text}

[출력 형식]
아래 키를 가진 JSON 객체 하나만 출력한다. 다른 글은 쓰지 않는다.
"reply": 사용자에게 보여 줄 답,
"events": 등록할 일정 후보 배열. 없으면 []. 각 항목은 "title"(20자 이내, 과목명 제외), "course"(수강 과목 중 해당하는 이름 그대로, 없으면 ""),
  "category"("과제","시험","팀플","수업","학사","기타" 중 하나), "date"("YYYY-MM-DD"), "time"("HH:MM", 모르면 ""), "location", "details"(제출 방식·분량·범위 등, 없으면 ""),
"terms": 이번 답에서 설명한 전공 용어 배열. 없으면 []. 각 항목은 "ko"(한국어 용어), "translated"({"영어 원어" if k == "ko" else lang + " 번역어"}),
  "course"(관련 수강 과목 이름 그대로, 없으면 ""), "summary"({lang}로 쓴 한두 문장 뜻풀이),
"material": 이번에 받은 강의자료를 정리한 객체. 강의자료가 아니면 null. 키는 "title"(30자 이내), "course"(수강 과목 이름 그대로, 없으면 ""),
  "summary"(서너 문장 요약), "points"(핵심 내용 3~6개 배열),
"start_id": 같이 시작할 일정의 id. 없으면 "",
"done_ids": 완료 처리할 일정 id 배열. 없으면 []."""


def ai_history():
    turns = []
    for m in st.session_state.messages[-12:]:
        role = "model" if m["role"] == "assistant" else "user"
        text = m["content"]
        for cid in ([m["cand"]] if m.get("cand") else []) + list(m.get("cands") or []):
            c = st.session_state.candidates.get(cid)
            if c:
                text += f'\n(화면에 표시한 일정 카드: {c["title"]} {c["date"]} {c["time"]} · 상태: {c["state"]})'
        if turns and turns[-1]["role"] == role:
            turns[-1]["parts"][0]["text"] += "\n\n" + text
        else:
            turns.append({"role": role, "parts": [{"text": text}]})
    if turns and turns[0]["role"] == "model":
        turns.insert(0, {"role": "user", "parts": [{"text": "(앱을 열었어요)"}]})
    return turns


FREE_AI = 10  # 하루 무료 AI 대화 횟수


def ai_left():
    ss = st.session_state
    k = today().isoformat()
    if ss.get("ai_day") != k:
        ss.ai_day, ss.ai_used = k, 0
    return FREE_AI - ss.get("ai_used", 0)


@st.dialog("오늘 무료 AI를 다 썼어요")
def paywall():
    H(f'<div style="text-align:center;padding:6px 0 4px"><img src="{LOGO}" style="width:64px;border-radius:16px">'
      f'<h3 style="margin:12px 0 4px">mate Plus로 계속 같이 해요</h3>'
      f'<p class="cm-note">무료는 하루 {FREE_AI}번까지 AI와 대화할 수 있어요. 내일 다시 채워져요.</p></div>')
    H('<div class="cm-cand" style="max-width:none"><div class="b">mate Plus · 월 5,900원</div><dl>'
      '<dt>AI 대화</dt><dd>하루 100번</dd><dt>강의 녹음</dt><dd>한 달 10시간</dd>'
      '<dt>공지 캡처</dt><dd>무제한, 더 빠른 모델</dd><dt>시험 대비</dt><dd>과목별 예상 문제 무제한</dd></dl></div>')
    if st.button("구독하기 (데모)", type="primary", width="stretch"):
        st.session_state.plus = "Plus"
        st.toast("데모라 실제 결제는 되지 않아요. Plus로 바꿔 드렸어요.")
        st.rerun()
    st.button("요금제 자세히 보기", width="stretch", on_click=go, args=("요금제",))


PLANS = [
    ("Free", "0원", "", "처음 써 보는 학생", False,
     ["AI 대화 하루 10번", "강의 녹음 받아쓰기 한 달 30분", "공지·시간표 캡처 인식 하루 3번",
      "캘린더·과제 보드·시간표", "마감 3일 전 알림", "용어 노트 (과목별 저장)"]),
    ("Plus", "5,900원", "/월", "학기 내내 쓰는 학생", True,
     ["AI 대화 하루 100번 (사실상 무제한)", "강의 녹음 받아쓰기 한 달 10시간", "공지·시간표 캡처 인식 무제한",
      "노트로 예상 문제·퀴즈 무제한", "더 빠른 AI 모델 우선 사용", "유학생 모국어 용어 풀이"]),
    ("Plus 1년", "59,000원", "/년", "두 달 무료 (월 4,917원꼴)", False,
     ["Plus 기능 전부", "학기 시작마다 시간표 자동 세팅", "방학 중 자격증 공부 노트",
      "구독 중 언제든 해지 가능"]),
]


def page_pricing():
    ss = st.session_state
    H('<div style="text-align:center;margin:18px 0 26px"><div class="cm-crumb" style="justify-content:center">요금제</div>'
      '<h1 class="cm-h1" style="font-size:32px">학기 내내, <mark>마감까지 같이</mark></h1>'
      '<p class="cm-lead" style="margin:0 auto">커피 한 잔 값으로 한 달 동안 모든 과제와 시험을 mate와 함께 챙겨요.</p></div>')
    cols = st.columns(3, gap="medium")
    for col, (name, price, per, who, best, feats) in zip(cols, PLANS):
        with col.container(key=f"plan_{PLANS.index((name, price, per, who, best, feats))}"):
            H(f'<div class="cm-plan{" best" if best else ""}">'
              + ('<span class="tag">학생 추천</span>' if best else '')
              + f'<b>{name}</b><small>{who}</small><div class="pr">{price}<em>{per}</em></div>'
              + '<ul>' + "".join(f"<li>{f}</li>" for f in feats) + '</ul></div>')
            cur = (name == "Free" and not ss.get("plus")) or (name != "Free" and ss.get("plus") == name)
            if cur:
                st.button("지금 쓰는 요금제", key=f"pl_{name}", disabled=True, width="stretch")
            elif name == "Free":
                st.button("Free로 돌아가기", key=f"pl_{name}", on_click=set_plan, args=("",), width="stretch")
            else:
                st.button(f"{name} 시작하기", key=f"pl_{name}", on_click=set_plan, args=(name,),
                          type="primary" if best else "secondary", width="stretch")
    H('<p class="cm-note" style="text-align:center;margin-top:22px">데모 화면이라 실제 결제는 되지 않아요. '
      '학교 이메일(ac.kr)로 가입하면 첫 달 무료 · 학교·학과 제휴 시 1인 월 4,900원 (연 단위 단체 계약)</p>')


def set_plan(name):
    st.session_state.plus = name or False
    if name:
        st.toast(f"{name}로 바꿨어요. (데모라 결제되지 않아요)", icon="🎓")


TERM_Q = re.compile(r"(뜻|의미|뭐야|뭐예요|뭔데|뭐지|무엇|설명해|meaning|what is)", re.I)


def last_user_text():
    for m in reversed(st.session_state.messages):
        if m["role"] == "user":
            return m["content"]
    return ""


def note_from_question(q, reply=""):
    """'옴니채널이 무슨 뜻이야?' 같은 질문이면 그 용어를 용어 노트에 넣는다."""
    q = str(q or "").strip()
    if not TERM_Q.search(q):
        return
    course, g = lookup_term(q)
    if g:
        k = lang_key()
        add_note(g["t"]["ko"], g["t"]["en"] if k == "ko" else g["t"][k], course, g["d"][k])
        return
    m = re.match(r"^\s*[\"'‘“]?(.{2,20}?)[\"'’”]?\s*(?:이|가|은|는|란|이란|라는\s*게|이라는\s*게|가\s*뭐|이\s*뭐)?\s*(?:무슨|뭐|무엇|뜻|의미|설명)", q)
    if not m:
        return
    word = re.sub(r"(이|가|은|는|란|이란)$", "", m.group(1).strip())
    if len(word) < 2:
        return
    plain = re.sub(r"\*\*|__|#", "", reply).strip()
    first = re.split(r"(?<=[.!?。])\s+|\n", plain)[0][:200] if plain else ""
    en = re.search(re.escape(word) + r"\s*\(([A-Za-z][A-Za-z \-&]{1,40})\)", plain)
    add_note(word, en.group(1) if en else "", focus_task()["course"] if focus_task() else "", first)


def ai_chat(upload=None):
    """마지막 사용자 메시지에 AI로 답한다. 성공하면 True."""
    ss = st.session_state
    turns = ai_history()
    if not turns or turns[-1]["role"] != "user":
        return False
    if upload:
        udata, umime = shrink_image(upload["data"], upload["mime"])
        turns[-1]["parts"].insert(0, {"inline_data": {"mime_type": umime or "image/png",
                                                      "data": base64.b64encode(udata).decode()}})
    body = {"system_instruction": {"parts": [{"text": ai_system()}]}, "contents": turns,
            "generationConfig": {"temperature": 0.4, "responseMimeType": "application/json"}}
    text, err = gemini_text(body, budget=75 if upload else 40)
    if err:
        ss.ai_err = err
        return False
    out = _loose_json(text)
    if isinstance(out, list):
        out = next((x for x in out if isinstance(x, dict)), None)
    if not isinstance(out, dict):
        out = {"reply": text}
    names = courses()
    cands = []
    for ev in out.get("events") or []:
        if not isinstance(ev, dict) or not dparse(ev.get("date")):
            continue
        course = str(ev.get("course") or "").strip()
        if course and course not in names:
            course = find_course(course)[0] or course
        c = {"id": uid(), "title": clean_title(str(ev.get("title") or "새 일정").strip(), course)[:40] or "새 일정",
             "category": ev.get("category") if ev.get("category") in CATS else "기타",
             "course": course, "date": dparse(ev["date"]).isoformat(),
             "time": _hhmm(ev.get("time")), "location": str(ev.get("location") or "").strip(),
             "details": str(ev.get("details") or "").strip(),
             "source": "공지 캡처" if upload else "대화", "state": "확인 필요"}
        for old in ss.candidates.values():
            if old["state"] == "확인 필요" and old["category"] == c["category"] and (
                    old["title"] == c["title"] or (c["course"] and old["course"] == c["course"])):
                old["state"] = "대체됨"
        ss.candidates[c["id"]] = c
        cands.append(c["id"])
    for tm in (out.get("terms") or [])[:5]:
        if isinstance(tm, dict):
            course = str(tm.get("course") or "").strip()
            if course and course not in names:
                course = find_course(course)[0]
            add_note(tm.get("ko"), tm.get("translated"), course, tm.get("summary"))
    mat = out.get("material")
    if isinstance(mat, dict) and (mat.get("summary") or mat.get("points")):
        save_material(mat, source=(upload or {}).get("name", "") or "대화")
    for i in out.get("done_ids") or []:
        e = get_event(str(i))
        if e:
            e["status"] = "완료"
            if ss.get("study_id") == e["id"]:
                ss.study_id = ""
    e = get_event(str(out.get("start_id") or ""))
    if e and e["status"] != "완료":
        ss.study_id = e["id"]
        if e["status"] == "시작 전":
            e["status"] = "진행 중"
    if not out.get("terms"):
        note_from_question(last_user_text(), str(out.get("reply") or ""))
    reply = str(out.get("reply") or "").strip() or ("일정을 찾았어요. 아래 카드를 확인해 주세요." if cands else "다시 한 번 말해 줄래요?")
    say("assistant", reply, cands=cands)
    return True


SMALL = re.compile(r"^(안녕|하이|ㅎㅇ|hi|hello|헬로|반가워|고마워|감사|땡큐|ㅋ+|ㅎ+|좋아|오케이|ok|응|웅|그래)[\s!?.~요하세세요]*$", re.I)


def small_talk(text):
    """인사나 짧은 대답은 AI를 부르지 않고 바로 답한다."""
    t = str(text or "").strip()
    if not t or not SMALL.match(t):
        return False
    name = st.session_state.profile.get("name", "")
    if re.match(r"^(고마워|감사|땡큐)", t):
        say("assistant", "천만에요! 또 챙길 일 있으면 언제든 말해 주세요.")
    elif re.match(r"^(안녕|하이|ㅎㅇ|hi|hello|헬로|반가워)", t, re.I):
        todo = [e for e in todo_items() if e["status"] != "완료" and (dparse(e["date"]) - today()).days >= 0]
        tail = (f" 지금 가장 가까운 마감은 **{label(todo[0])}**({dday(dparse(todo[0]['date']))})예요. 같이 시작해 볼까요?"
                if todo else " 오늘 새로 생긴 과제나 일정이 있으면 편하게 말해 주세요.")
        say("assistant", f"안녕하세요{', ' + name + '님' if name else ''}!" + tail)
    else:
        say("assistant", "좋아요! 다음에 할 일을 말해 주면 바로 도와드릴게요.")
    return True


def answer(pending):
    """대기 중인 사용자 메시지에 답한다. AI가 안 되면 규칙 기반으로 답한다."""
    ss = st.session_state
    text, upload = pending.get("text", ""), pending.get("file")
    if pending.get("sample"):
        respond_to_capture()
        return
    if not upload and small_talk(text):
        return
    if ai_ready() and not ss.get("plus") and ai_left() <= 0:
        ss.show_paywall = True
        say("assistant", "오늘 무료 AI 대화를 다 썼어요. 기본 방식으로 답할게요.")
    elif ai_ready():
        ss.ai_err = ""
        ss.ai_used = ss.get("ai_used", 0) + 1
        if ai_chat(upload):
            return
        say("assistant", f"AI 답변을 받지 못했어요. {ss.get('ai_err', '')} 우선 기본 방식으로 답할게요.")
    if upload:
        respond_to_capture(had_file=True)
    elif text:
        respond(text)


def ask(text, **pending):
    """사용자 메시지를 대화에 올리고 답변을 예약한다."""
    say("user", text, **({"shot": True} if pending.get("sample") else {}))
    st.session_state.pending = {"text": text, **pending}


def start_study(e):
    """과제 하나를 골라 대화에서 같이 시작한다."""
    ss = st.session_state
    if e["status"] == "시작 전":
        e["status"] = "진행 중"
    ss.study_id = e["id"]
    if ai_ready():
        ask(f"{label(e)} 같이 시작할래")
        ss.page = "대화"
    else:
        ss.page = "함께 학습"


def greeting():
    p = st.session_state.profile
    h = now().hour
    hello = "좋은 아침이에요" if h < 11 else ("좋은 오후예요" if h < 18 else "좋은 저녁이에요")
    t = today()
    cls = [e for e in events_on(t) if e["category"] == "수업"]
    other = [e for e in events_on(t) if e["category"] in ("팀플", "기타") and not e["weekly"]]
    parts = [f"{hello}, {p['name']}님!"]
    if cls:
        parts.append("오늘은 " + ", ".join(f"**{e['title']}**({e['time']})" for e in cls) + " 수업이 있어요.")
    else:
        parts.append("오늘은 수업이 없는 날이에요.")
    if other:
        parts.append("그리고 " + ", ".join(f"{e['title']}({tlabel(e)})" for e in other) + "도 있어요.")
    todo = [e for e in todo_items() if e["status"] != "완료" and (dparse(e["date"]) - t).days >= 0]
    soon = [e for e in todo if (dparse(e["date"]) - t).days <= 3]
    if soon:
        parts.append("\n\n마감이 가까운 일이에요.\n" + "\n".join(
            f"- {ICON.get(e['category'], '')} {label(e)} · {dday(dparse(e['date']))}" for e in soon))
    exams = [e for e in todo if e["category"] == "시험" and 3 < (dparse(e["date"]) - t).days <= 10]
    if exams:
        parts.append(f"\n\n**{label(exams[0])}**까지 {(dparse(exams[0]['date']) - t).days}일 남았어요.")
    doing = [e for e in todo if e["status"] == "진행 중"]
    if doing:
        parts.append(f"\n\n지난번에 시작한 **{label(doing[0])}**, 어디까지 진행했나요? 알려 주면 오늘 할 일을 같이 정해요.")
    elif soon:
        parts.append(f"\n\n**{label(soon[0])}**, 아직 시작 전이에요. 지금 같이 시작해 볼까요?")
    else:
        parts.append("\n\n오늘 새로 생긴 과제나 일정이 있나요?")
    return " ".join(parts).replace(" \n", "\n")


def ensure_greeting():
    key = today().isoformat()
    if st.session_state.greeted != key:
        say("assistant", greeting(), daily=True)
        st.session_state.greeted = key


# ─────────────────────────────────────────────────────────────
# 로그인(구글)과 저장(Supabase) · Secrets에 값이 있을 때만 동작
# ─────────────────────────────────────────────────────────────
SAVE_KEYS = ["notes", "materials", "demo", "onboarded", "profile", "events", "messages", "candidates", "greeted",
             "stages", "plan_done", "tt_rows", "study_id"]


def auth_on():
    try:
        a = st.secrets.get("auth", None)
        return bool(a and a.get("client_id") and a.get("client_secret"))
    except Exception:
        return False


def logged_in():
    if not auth_on():
        return False
    try:
        return bool(st.user.is_logged_in)
    except Exception:
        return False


def user_email():
    try:
        return str(getattr(st.user, "email", "") or "").strip().lower()
    except Exception:
        return ""


def user_name():
    try:
        return str(getattr(st.user, "given_name", "") or getattr(st.user, "name", "") or "").strip()
    except Exception:
        return ""


def store_on():
    return bool(_secret("SUPABASE_URL") and _secret("SUPABASE_KEY"))


def _sb(method, params=None, body=None, prefer=""):
    key = _secret("SUPABASE_KEY")
    headers = {"apikey": key, "Authorization": f"Bearer {key}", "Content-Type": "application/json"}
    if prefer:
        headers["Prefer"] = prefer
    url = _secret("SUPABASE_URL").rstrip("/") + "/rest/v1/campus_mate"
    return requests.request(method, url, headers=headers, params=params, json=body, timeout=20)


def load_user():
    """로그인 직후 한 번, 저장해 둔 내 정보를 불러온다."""
    ss = st.session_state
    email = user_email()
    if not email or ss.get("loaded_for") == email:
        return
    ss.loaded_for = email
    ss.store_ok = False
    if not store_on():
        return
    if _bad_key(_secret("SUPABASE_KEY")) or _bad_key(_secret("SUPABASE_URL")):
        ss.store_msg = "Secrets의 SUPABASE_URL 또는 SUPABASE_KEY 값이 올바르지 않아요. 이번에는 저장되지 않아요."
        return
    try:
        r = _sb("GET", params={"email": f"eq.{email}", "select": "data"})
    except Exception as e:
        ss.store_msg = f"저장소에 연결하지 못했어요 ({type(e).__name__}). 이번에는 저장되지 않아요."
        return
    if r.status_code != 200:
        ss.store_msg = f"저장소에서 내 정보를 불러오지 못했어요 (코드 {r.status_code}). 이번에는 저장되지 않아요."
        return
    ss.store_ok = True
    rows = r.json()
    data = rows[0].get("data") if rows else None
    if isinstance(data, dict) and data:
        for k in SAVE_KEYS:
            if k in data:
                ss[k] = data[k]
        ss.stages = {int(k): bool(v) for k, v in (ss.get("stages") or {}).items()}
        for n in (3, 2, 1, 0):
            ss.stages.setdefault(n, True)
        ss.saved_sig = hashlib.md5(json.dumps({k: ss.get(k) for k in SAVE_KEYS}, sort_keys=True,
                                              ensure_ascii=False, default=str).encode()).hexdigest()
        ss.page = "홈"


def save_user():
    """바뀐 내용이 있을 때만 저장한다."""
    ss = st.session_state
    if not logged_in() or not ss.get("store_ok"):
        return
    snap = {k: ss.get(k) for k in SAVE_KEYS}
    snap["messages"] = (snap.get("messages") or [])[-80:]
    raw = json.dumps(snap, sort_keys=True, ensure_ascii=False, default=str)
    sig = hashlib.md5(raw.encode()).hexdigest()
    if ss.get("saved_sig") == sig:
        return
    try:
        r = _sb("POST", params={"on_conflict": "email"},
                body=[{"email": user_email(), "data": json.loads(raw), "updated_at": now().isoformat()}],
                prefer="resolution=merge-duplicates,return=minimal")
        if r.status_code in (200, 201, 204):
            ss.saved_sig = sig
            ss.store_msg = ""
        else:
            ss.store_msg = f"저장하지 못했어요 (코드 {r.status_code})."
    except Exception:
        ss.store_msg = "저장소에 연결하지 못했어요."


def enter_guest():
    st.session_state.guest = True


def leave_guest():
    st.session_state.guest = False


def demo_html():
    """첫 화면 오른쪽: 말하기 → 일정 카드 → 캘린더 → 알림 → 같이 공부로 이어지는 흐름을 차례로 보여 준다."""
    t = today()
    fri = t + timedelta(days=(4 - t.weekday()) % 7 or 7)
    ws = fri - timedelta(days=fri.weekday())
    bg, fg = BLOCK_COLORS[0]
    days = "".join(
        f'<div class="d{" on" if i == 4 else ""}"><small>{DAYS[i]}</small><b>{(ws + timedelta(days=i)).day}</b>'
        + (f'<i style="background:{bg};color:{fg}">📝 보고서</i>' if i == 4 else "") + "</div>" for i in range(7))
    me = lambda n, text: f'<div class="cm-s s{n} me"><span>{text}</span></div>'
    mate = lambda n, inner: f'<div class="cm-s s{n} mate"><img src="{LOGO}" alt=""><div class="bub">{inner}</div></div>'
    card = (f'<div class="mini"><div><span class="cm-chip">📝 과제</span> '
            f'<span class="cm-chip" style="background:{bg};color:{fg}">유통경로관리</span></div>'
            f'<b>보고서</b><small>{fmt_date(fri)} · 시간 미정</small></div>')
    return ('<div class="cm-demobox" role="img" aria-label="mate 사용 흐름: 말로 일정을 등록하고, 마감 전에 알림을 받고, AI와 과제를 같이 시작하는 모습">'
            + me(1, "금요일까지 유통 보고서 내야 해")
            + mate(2, "카드를 확인해 주세요. 제출 시간은 정해져 있나요?" + card)
            + f'<div class="cm-s s3 cal"><div class="ok">캘린더에 등록됨</div><div class="wk">{days}</div></div>'
            + '<div class="cm-s s4 al"><b>3일 전 · 과제 시작 알림</b><span>지금 시작하면 여유 있게 끝낼 수 있어요.</span></div>'
            + me(5, "이 과제 같이 시작할래")
            + mate(6, "좋아요, 주제부터 정해 볼까요? <b>경로 갈등</b>(Channel Conflict) 사례는 어때요?"
                   '<div class="saved">용어 노트에 저장됨 · 경로 갈등</div>')
            + '</div><p class="cm-note" style="max-width:440px;margin:12px 0 0 auto;text-align:center">'
              '말하면 일정이 되고, 일정은 공부로 이어져요.</p>')


def page_login():
    left, right = st.columns([5, 4], gap="large")
    with left:
        H(hero())
        H('<h1 class="cm-big">강의는 노트로,<br>공지는 <span class="hl">캘린더로</span></h1>'
          '<p class="cm-lead">강의를 녹음하면 스크립트와 요약이 남고, 공지를 캡처하면 마감이 캘린더에 들어가요. '
          '마감 3일 전부터 먼저 알려 주고, 과제를 시작할 땐 그 노트를 펼쳐 같이 풀어요.</p>'
          '<div class="cm-feat"><div><b>녹음하면 노트로</b>시간이 찍힌 스크립트, 요약, 전공 용어</div>'
          '<div><b>캡처하면 일정으로</b>과목, 마감, 제출 방식을 찾아 등록</div>'
          '<div><b>마감 전엔 같이</b>계획부터 초안 검토, 예상 문제까지</div></div>')
        a, b, _ = st.columns([2, 2, 2])
        a.button("Google로 로그인", type="primary", on_click=st.login, width="stretch")
        b.button("로그인 없이 둘러보기", on_click=enter_guest, width="stretch")
        H('<p class="cm-note">로그인에는 구글 계정의 이름과 이메일만 사용해요. '
          '둘러보기로 들어가면 창을 닫을 때 내용이 사라져요.</p>')
    with right:
        H(demo_html())


# ─────────────────────────────────────────────────────────────
# 상태 초기화
# ─────────────────────────────────────────────────────────────
def init():
    ss = st.session_state
    ss.setdefault("onboarded", False)
    ss.setdefault("demo", False)
    ss.setdefault("ob_step", 1)
    ss.setdefault("page", "홈")
    ss.setdefault("hub", "")
    ss.setdefault("menu", "")
    ss.setdefault("course_sel", "")
    ss.setdefault("note_id", "")
    ss.setdefault("profile", {"name": "", "school": "", "major": "", "grade": "", "kind": "한국인 학생",
                              "nation": "", "lang": "한국어"})
    ss.setdefault("events", [])
    ss.setdefault("messages", [])
    ss.setdefault("candidates", {})
    ss.setdefault("greeted", "")
    ss.setdefault("stages", {3: True, 2: True, 1: True, 0: True})
    ss.setdefault("study_id", "")
    ss.setdefault("plan_done", {})
    ss.setdefault("tt_rows", None)
    ss.setdefault("pending", None)
    ss.setdefault("notes", [])
    ss.setdefault("materials", [])
    ss.setdefault("cal_view", "월간")
    ss.setdefault("cal_sel", today())


def strip_samples():
    """직접 가입한 사용자의 일정에서 예시 과제·팀플을 뺀다."""
    ss = st.session_state
    if ss.get("demo") or not ss.get("events"):
        return
    keys = {(e["title"], e["details"]) for e in sample_tasks()}
    kept = [e for e in ss.events if (e.get("title"), e.get("details")) not in keys]
    if len(kept) != len(ss.events):
        ss.events = kept


def finish_onboarding(with_samples=False):
    ss = st.session_state
    ss.demo = bool(with_samples)
    rows = ss.tt_rows if ss.tt_rows is not None else SAMPLE_TIMETABLE
    ss.events = academic_events(ss.profile["school"]) + class_events(rows)
    ss.messages, ss.candidates, ss.greeted, ss.notes, ss.materials = [], {}, "", [], []
    if with_samples:
        ss.events += sample_tasks()
        sample_materials()
    ss.onboarded = True
    ss.page = "홈"


def quick_start():
    st.session_state.profile = {"name": "서현", "school": "세종대학교", "major": "경영학부", "grade": "3학년",
                                "kind": "한국인 학생", "nation": "", "lang": "한국어"}
    st.session_state.tt_rows = None
    finish_onboarding(True)


def reset_all():
    keep = {k: st.session_state[k] for k in ("guest", "loaded_for", "store_ok") if k in st.session_state}
    for k in list(st.session_state.keys()):
        del st.session_state[k]
    for k, v in keep.items():
        st.session_state[k] = v


# ─────────────────────────────────────────────────────────────
# 화면: 시작하기 (회원가입 → 학사일정·시간표 → 확인)
# ─────────────────────────────────────────────────────────────
def page_onboarding():
    ss = st.session_state
    step = ss.ob_step
    left, right = st.columns([5, 4], gap="large")
    with left:
        H(brand())
        H('<h1 class="cm-big">강의는 노트로,<br>공지는 <span class="hl">캘린더로</span></h1>'
          '<p class="cm-lead">강의 녹음과 자료는 스크립트·요약·용어 노트로, LMS 공지와 단톡방에 흩어진 과제는 캘린더로 모아요. '
          '마감 3일 전부터 챙겨 주고, 시작할 땐 같이 공부해요. 유학생에게는 전공 용어를 모국어로 풀어 줘요.</p>')
        labels = ["내 정보", "학사일정·시간표", "확인"]
        H('<ol class="cm-steps">' + "".join(
            f'<li class="{"on" if i + 1 == step else ("done" if i + 1 < step else "")}">{l}</li>'
            for i, l in enumerate(labels)) + "</ol>")

        if step == 1:
            p = ss.profile
            a, b = st.columns(2)
            name = a.text_input("이름 또는 닉네임", value=p["name"] or user_name(), placeholder="예: 서현")
            school = b.selectbox("학교", SCHOOLS, index=SCHOOLS.index(p["school"]) if p["school"] in SCHOOLS else 0)
            a, b = st.columns(2)
            major = a.text_input("전공·학과", value=p["major"], placeholder="예: 경영학부")
            grades = ["1학년", "2학년", "3학년", "4학년", "대학원"]
            grade = b.selectbox("학년", grades, index=grades.index(p["grade"]) if p["grade"] in grades else 0)
            kind = st.radio("구분", ["한국인 학생", "외국인 유학생"], horizontal=True,
                            index=0 if p["kind"] == "한국인 학생" else 1)
            nation, lang = "", "한국어"
            if kind == "외국인 유학생":
                a, b = st.columns(2)
                nation = a.text_input("국적", value=p["nation"], placeholder="예: 일본")
                lang = b.selectbox("용어 해설을 받을 언어", ["English", "日本語", "中文"])
            H('<p class="cm-note">생년월일은 받지 않아요. 일정 관리에 필요한 정보만 물어봅니다.</p>')
            if st.button("다음: 학사일정 불러오기", type="primary"):
                if not name.strip():
                    st.error("이름이나 닉네임을 입력해 주세요.")
                else:
                    ss.profile = {"name": name.strip(), "school": school, "major": major.strip(),
                                  "grade": grade, "kind": kind, "nation": nation.strip(), "lang": lang}
                    ss.ob_step = 2
                    st.rerun()

        elif step == 2:
            school = ss.profile["school"]
            acad = academic_events(school)
            H(f'<div class="cm-h2">{esc(school)} 학사일정 {len(acad)}건을 불러왔어요 '
              '<span class="cm-demo">데모용 예시 일정</span></div>')
            H("".join(
                f'<div class="cm-row"><div class="t" style="width:150px">{fmt_date(dparse(e["date"]))}'
                + (f' ~ {dparse(e["end"]).month}/{dparse(e["end"]).day}' if e["end"] else "")
                + f'</div><div><div class="b">{esc(e["title"])}</div></div></div>' for e in acad))
            st.write("")
            H('<div class="cm-h2">에브리타임 시간표 캡처를 올려 주세요</div>')
            up = st.file_uploader("시간표 캡처", type=["png", "jpg", "jpeg"], label_visibility="collapsed")
            if up is not None and ai_ready():
                raw = up.getvalue()
                sig = hashlib.md5(raw).hexdigest()
                if ss.get("tt_sig") != sig:
                    with st.spinner("시간표를 읽고 있어요"):
                        rows, err = read_timetable(raw, getattr(up, "type", "") or "image/png")
                    ss.tt_sig = sig
                    ss.tt_msg = err or f"수업 {len(rows)}건을 읽었어요. 틀린 곳이 있으면 아래 표에서 고쳐 주세요."
                    ss.tt_ok = not err
                    if not err:
                        ss.tt_rows = rows
                        ss.tt_ver = ss.get("tt_ver", 0) + 1
                (st.success if ss.get("tt_ok") else st.warning)(ss.get("tt_msg", ""))
            elif up is not None:
                st.info("AI 키가 연결되지 않아 이미지를 읽지 못했어요. 아래 예시 표를 내 시간표에 맞게 고쳐 쓰면 돼요.")
            if ai_ready():
                H('<p class="cm-note">캡처를 올리면 AI가 수업을 읽어 아래 표를 채워요. 캡처가 없으면 예시 표를 고쳐 써도 돼요. '
                  '칸을 눌러 고치거나 맨 아래 줄에 수업을 추가할 수 있어요.</p>')
            else:
                H('<p class="cm-note">캡처가 없어도 괜찮아요. 아래 표가 인식 결과 예시예요. '
                  '칸을 눌러 고치거나 맨 아래 줄에 수업을 추가할 수 있어요.</p>')
            edited = st.data_editor(
                ss.tt_rows if ss.tt_rows is not None else SAMPLE_TIMETABLE,
                num_rows="dynamic", hide_index=True, key=f"tt_editor_{ss.get('tt_ver', 0)}",
                column_config={"요일": st.column_config.SelectboxColumn("요일", options=DAYS + [ONLINE], required=True,
                                                                     help="시간이 정해지지 않은 온라인 강의는 ‘온라인’을 고르세요."),
                               "시작": st.column_config.TextColumn("시작", help="예: 10:30"),
                               "종료": st.column_config.TextColumn("종료", help="예: 12:00")})
            a, b, _ = st.columns([1, 2, 3])
            if a.button("이전"):
                ss.ob_step = 1
                st.rerun()
            if b.button("다음: 확인하기", type="primary"):
                rows = edited if isinstance(edited, list) else edited.to_dict("records")
                ss.tt_rows = [r for r in rows if str(r.get("강의명") or "").strip()]
                ss.ob_step = 3
                st.rerun()

        else:
            p = ss.profile
            rows = ss.tt_rows if ss.tt_rows is not None else SAMPLE_TIMETABLE
            names = []
            for r in rows:
                if r["강의명"] not in names:
                    names.append(r["강의명"])
            who = f'{p["school"]} {p["major"]} {p["grade"]}'.strip()
            extra = f' · {p["nation"]} · 해설 언어 {p["lang"]}' if p["kind"] == "외국인 유학생" else ""
            H(f'<div class="cm-cand"><div class="b">{esc(p["name"])}님의 캠퍼스</div><dl>'
              f'<dt>소속</dt><dd>{esc(who)}{esc(extra)}</dd>'
              f'<dt>학사일정</dt><dd>{len(academic_events(p["school"]))}건 등록 예정</dd>'
              f'<dt>수업</dt><dd>{esc(", ".join(names))} (매주 반복 {len([r for r in rows if r.get("요일") in DAYS])}건)</dd>'
              '<dt>알림</dt><dd>마감 3일 전, 2일 전, 1일 전, 당일</dd></dl></div>')
            a, b, _ = st.columns([1, 2, 3])
            if a.button("이전"):
                ss.ob_step = 2
                st.rerun()
            if b.button("mate 시작하기", type="primary"):
                finish_onboarding(False)
                st.rerun()

    with right:
        t = today() + timedelta(days=5)
        H('<div style="height:54px"></div>'
          '<div class="cm-shot" style="margin-left:auto"><div class="bar"><span>LMS 공지사항</span><span>캡처</span></div>'
          '<b>[유통경로관리] 중간보고서 제출 안내</b><br>'
          f'제출 기한: <span class="cm-mark">{t.month}월 {t.day}일({DAYS[t.weekday()]}) 23:59</span><br>'
          '제출 방식: <span class="cm-mark">LMS 과제함 PDF</span><br>분량: A4 5매 이내</div>'
          '<div style="height:14px"></div>'
          '<div class="cm-cand" style="max-width:420px">' + chip("과제") +
          '<div class="b">유통경로관리 중간보고서</div><dl>'
          f'<dt>마감</dt><dd>{fmt_date(t)} 23:59</dd><dt>제출</dt><dd>LMS 과제함 PDF</dd>'
          f'<dt>알림</dt><dd>{fmt_date(t - timedelta(days=3))}부터 매일</dd></dl>'
          '<div class="cm-ok" style="margin-top:10px">캘린더에 등록됨</div></div>')
        st.write("")
        H('<p class="cm-note" style="max-width:420px">가입 없이 먼저 보고 싶다면 예시 프로필로 바로 들어가 보세요.</p>')
        st.button("예시 프로필로 바로 둘러보기", on_click=quick_start)


# ─────────────────────────────────────────────────────────────
# 화면: 오늘 (대화)
# ─────────────────────────────────────────────────────────────
def candidate_card(c):
    d = dparse(c["date"])
    is_task = c["category"] in ("과제", "시험")
    rows = [("과목", c["course"] or "미지정"), ("날짜", fmt_date(d)),
            ("시간", c["time"] or ("미정" if is_task else "종일"))]
    if c["location"]:
        rows.append(("장소", c["location"]))
    for line in (c["details"] or "").split("\n"):
        if ":" in line:
            k, v = line.split(":", 1)
            rows.append((k.strip(), v.strip()))
        elif line.strip():
            rows.append(("메모", line.strip()))
    tail = {"등록됨": '<div class="cm-ok" style="margin-top:10px">캘린더에 등록됨</div>',
            "취소": '<div class="cm-note" style="margin-top:10px">등록하지 않았어요.</div>',
            "대체됨": '<div class="cm-note" style="margin-top:10px">아래 새 카드로 바뀌었어요.</div>'}.get(c["state"], "")
    H('<div class="cm-cand">' + chip(c["category"]) + " " + cchip(c["course"])
      + f'<div class="b">{esc(c["title"])}</div><dl>'
      + "".join(f"<dt>{esc(k)}</dt><dd>{esc(v)}</dd>" for k, v in rows) + "</dl>" + tail + "</div>")
    if c["state"] != "확인 필요":
        return
    dup = find_dup(c)
    if dup:
        st.warning(f"같은 날에 비슷한 일정이 이미 있어요: {dup['title']}. 새로 추가하는 대신 기존 일정을 고칠 수 있어요.")
    no_time = is_task and not c["time"]
    if no_time:
        H('<p class="cm-note" style="margin:2px 0 6px">제출 시간이 정해지지 않았어요. 시간을 말해 주거나 아래에서 골라 주세요.</p>')
    cols = st.columns([2.2, 1.8, 1, 1, 1.4] if no_time else [2.2, 1, 1, 3.4], vertical_alignment="center")
    if cols[0].button("시간 미정으로 등록" if no_time else "캘린더에 등록", key="ok_" + c["id"], type="primary", width="stretch"):
        register(c)
        st.rerun()
    nxt = 1
    if no_time:
        if cols[1].button("23:59로 등록", key="t_" + c["id"], width="stretch"):
            c["time"] = "23:59"
            register(c)
            st.rerun()
        nxt = 2
    with cols[nxt].popover("수정", width="stretch"):
        with st.form("f_" + c["id"]):
            title = st.text_input("일정 이름", value=c["title"])
            cat = st.selectbox("구분", CATS, index=CATS.index(c["category"]))
            opts = ["미지정"] + courses()
            course = st.selectbox("과목", opts, index=opts.index(c["course"]) if c["course"] in opts else 0)
            day = st.date_input("날짜", value=d or today())
            tm = st.text_input("시간", value=c["time"], placeholder="예: 23:59 (비우면 미정)")
            det = st.text_area("메모", value=c["details"], height=80)
            if st.form_submit_button("고치기", type="primary"):
                c.update(title=title.strip() or c["title"], category=cat,
                         course="" if course == "미지정" else course, date=day.isoformat(),
                         time=(_hhmm(tm) or parse_time(tm)[0]) if tm.strip() else "", details=det.strip())
                st.rerun()
    if cols[nxt + 1].button("버리기", key="no_" + c["id"], width="stretch"):
        c["state"] = "취소"
        st.rerun()


def register(c):
    e = new_event(c["title"], c["category"], dparse(c["date"]), time=c["time"], course=c["course"],
                  location=c["location"], details=c["details"], source=c["source"])
    st.session_state.events.append(e)
    c["state"] = "등록됨"
    if c["category"] in ("과제", "시험"):
        first = dparse(c["date"]) - timedelta(days=3)
        when = "오늘" if first <= today() else fmt_date(first)
        say("assistant", f"등록했어요. {when}부터 마감일까지 매일 알려 드릴게요. "
            "시작하고 싶을 때 “이 과제 시작할래”라고 말해 주세요.")
    else:
        say("assistant", "캘린더에 등록했어요.")


def shot_html():
    n = notice_sample()
    return ('<div class="cm-shot"><div class="bar"><span>LMS 공지사항</span><span>예시 캡처</span></div>'
            f'<b>[{n["course"]}] {n["title"]}</b><br>제출 기한: {n["date"].month}월 {n["date"].day}일'
            f'({DAYS[n["date"].weekday()]}) {n["time"]}<br>제출 방식: {n["how"]}<br>분량: {n["size"]}</div>')


def ex_capture():
    ask("이 공지 캡처 등록해 줘", sample=True)


def ex_text():
    ask("다음 주 수요일 오후 2시에 유통 팀플 회의 있어")


def ex_start():
    ask("이 과제 이제 시작할래!")


def ex_term():
    ask("경로 갈등이 무슨 뜻이야?")


def end_focus():
    st.session_state.study_id = ""


def page_chat():
    ss = st.session_state
    ensure_greeting()
    take_prompt(st.chat_input("일정을 말하거나 과제를 같이 시작하자고 해 보세요",
                              accept_file=True, file_type=["png", "jpg", "jpeg", "pdf"]))

    H('<h1 class="cm-h1">AI 메이트</h1>'
      '<p class="cm-lead">일정을 말하거나 공지 캡처를 올리면 캘린더에 넣고, 과제를 시작할 때는 노트를 참고해 같이 풀어요.</p>'
      + ('' if not ai_ready() else (f'<p class="cm-note">mate {ss.get("plus")} · AI 무제한</p>' if ss.get("plus")
         else f'<p class="cm-note">오늘 남은 무료 AI 대화 {max(ai_left(), 0)}번</p>')))
    f = focus_task()
    if f:
        a, b = st.columns([5, 1.2])
        a.markdown(f'<div class="cm-alert" style="margin:0"><div class="k">지금 같이 하는 중</div>'
                   f'<div class="b">{esc(label(f))}</div>'
                   f'<div class="s">{fmt_date(dparse(f["date"]))} {esc(tlabel(f))} 마감 · {dday(dparse(f["date"]))}</div></div>',
                   unsafe_allow_html=True)
        b.button("여기까지 하기", on_click=end_focus, width="stretch")
    for m in ss.messages:
        with st.chat_message(m["role"], avatar=LOGO_IMG if m["role"] == "assistant" else ":material/person:"):
            if m.get("shot"):
                H(shot_html())
            st.markdown(fix_md(m["content"]), unsafe_allow_html=True)
            for cid in ([m["cand"]] if m.get("cand") else []) + list(m.get("cands") or []):
                if cid in ss.candidates:
                    candidate_card(ss.candidates[cid])
            if m.get("study") and get_event(m["study"]) and not ai_ready():
                if st.button("함께 학습 열기", key="st_" + m["id"], type="primary"):
                    go("함께 학습", study_id=m["study"])
                    st.rerun()
    if ss.get("pending"):
        pending = ss.pending
        with st.chat_message("assistant", avatar=LOGO_IMG):
            with st.spinner("생각하고 있어요"):
                try:
                    answer(pending)
                except Exception as e:
                    say("assistant", f"답을 만드는 중에 문제가 생겼어요 ({type(e).__name__}). 한 번 더 말해 줄래요?")
        if ss.get("pending") is pending:
            ss.pending = None
        st.rerun()
    if len([m for m in ss.messages if m["role"] == "user"]) > 0:
        return
    H('<p class="cm-note" style="margin:18px 0 6px">이렇게 말해 보세요</p>')
    a, b, c, d, _ = st.columns([1, 1, 1, 1, 1.2])
    a.button("공지 캡처 올리기", on_click=ex_capture, width="stretch")
    b.button("말로 일정 등록", on_click=ex_text, width="stretch")
    c.button("과제 시작할래", on_click=ex_start, width="stretch")
    d.button("용어 물어보기", on_click=ex_term, width="stretch")


def page_today():
    t = today()
    al = alerts()
    H(f'<h1 class="cm-h1">{t.month}월 {t.day}일 {DAYS[t.weekday()]}요일, <mark>챙길 일 {len(al)}건</mark></h1>'
      '<p class="cm-lead">마감이 3일 안으로 들어온 일과 오늘 일정을 한눈에 봐요.</p>')
    left, right = st.columns([6, 5], gap="large")
    with left:
        H('<div class="cm-h2">마감 알림</div>')
        if not al:
            cheer("지금은 급한 마감이 없어요", "마감 3일 전이 되면 여기서 먼저 알려 드릴게요.")
        for e, k, title, sub in al:
            bg, fg = ev_color(e)
            H(f'<div class="cm-alert" style="border-left:6px solid {fg}"><div class="k">{esc(k)} · {esc(title)}</div>'
              f'<div class="b">{ICON.get(e["category"], "")} {esc(label(e))}</div>'
              f'<div class="s">{fmt_date(dparse(e["date"]))} {esc(tlabel(e))} 마감. {esc(sub)}</div></div>')
            a, b, _ = st.columns([1.3, 1.3, 2])
            if a.button("같이 시작하기" if e["status"] == "시작 전" else "이어서 하기", key="al_s_" + e["id"], width="stretch"):
                start_study(e)
                st.rerun()
            if b.button("제출했어요", key="al_d_" + e["id"], width="stretch"):
                e["status"] = "완료"
                st.session_state.praise = e["title"]
                st.rerun()
            st.write("")
    with right:
        for name, day in (("오늘 일정", t), ("내일 일정", t + timedelta(days=1))):
            H(f'<div class="cm-h2">{name}</div>')
            items = events_on(day)
            if not items:
                H(f'<div class="cm-empty">{name[:2]}은 등록된 일정이 없어요.</div>')
            else:
                H("".join(day_row(e) for e in items))
            st.write("")
        st.button("새 일정은 대화로 등록하기", on_click=go, args=("대화",))


# ─────────────────────────────────────────────────────────────
# 화면: 캘린더
# ─────────────────────────────────────────────────────────────
def ics_text():
    def stamp(d, tm):
        if tm:
            return f"{d.strftime('%Y%m%d')}T{tm.replace(':', '')}00"
        return d.strftime("%Y%m%d")

    def clean(s):
        return str(s).replace("\\", "\\\\").replace(",", "\\,").replace(";", "\\;").replace("\n", "\\n")

    L = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//mate//KO", "CALSCALE:GREGORIAN",
         "X-WR-CALNAME:mate", "X-WR-TIMEZONE:Asia/Seoul"]
    for e in st.session_state.events:
        d = dparse(e["date"])
        if not d:
            continue
        L += ["BEGIN:VEVENT", f"UID:{e['id']}@campusmate", f"DTSTAMP:{now().strftime('%Y%m%dT%H%M%S')}",
              f"SUMMARY:{clean(('[' + e['category'] + '] ') + e['title'])}"]
        if e["time"]:
            L.append(f"DTSTART;TZID=Asia/Seoul:{stamp(d, e['time'])}")
            if e["end_time"]:
                L.append(f"DTEND;TZID=Asia/Seoul:{stamp(d, e['end_time'])}")
        else:
            end = (dparse(e["end"]) or d) + timedelta(days=1)
            L += [f"DTSTART;VALUE=DATE:{stamp(d, '')}", f"DTEND;VALUE=DATE:{stamp(end, '')}"]
        if e["weekly"]:
            u = dparse(e["until"])
            L.append("RRULE:FREQ=WEEKLY" + (f";UNTIL={u.strftime('%Y%m%d')}T145959Z" if u else ""))
        if e["location"]:
            L.append(f"LOCATION:{clean(e['location'])}")
        if e["details"]:
            L.append(f"DESCRIPTION:{clean(e['details'])}")
        if e["category"] in ("과제", "시험"):
            for n in (3, 2, 1):
                L += ["BEGIN:VALARM", "ACTION:DISPLAY", f"DESCRIPTION:{clean(e['title'])}",
                      f"TRIGGER:-P{n}D", "END:VALARM"]
        L.append("END:VEVENT")
    L.append("END:VCALENDAR")
    return "\r\n".join(L)


def day_row(e):
    bg, fg = ev_color(e)
    sub = e["category"] + (" · " + e["course"] if e["course"] and e["category"] != "수업" else "") \
        + (" · " + e["location"] if e["location"] else "")
    return (f'<div class="cm-row"><div class="t">{esc(tlabel(e) if e["time"] or e["category"] in ("과제", "시험") else "종일")}</div>'
            f'<div class="bar" style="background:{fg}"></div>'
            f'<div><div class="b">{ICON.get(e["category"], "")} {esc(e["title"])}</div>'
            f'<div class="s">{esc(sub)}</div></div></div>')


def cal_move(delta):
    ss = st.session_state
    sel = ss.cal_sel if isinstance(ss.get("cal_sel"), date) else today()
    if ss.get("cal_view") == "주간":
        ss.cal_sel = sel + timedelta(days=7 * delta)
        return
    y, m = sel.year, sel.month + delta
    if m < 1:
        y, m = y - 1, 12
    elif m > 12:
        y, m = y + 1, 1
    t = today()
    ss.cal_sel = t if (y, m) == (t.year, t.month) else date(y, m, 1)


def cal_today():
    st.session_state.cal_sel = today()


def is_span(e):
    return bool(not e["weekly"] and e["end"] and dparse(e["end"]) and dparse(e["date"]) and dparse(e["end"]) > dparse(e["date"]))


def month_html(y, m, show_cls, sel):
    out = '<div class="cm-cal"><div class="cm-calhd">' + "".join(f"<div>{x}</div>" for x in DAYS) + "</div>"
    spans = [e for e in st.session_state.events if is_span(e)]
    for week in pycal.Calendar(firstweekday=0).monthdatescalendar(y, m):
        ws, we = week[0], week[-1]
        cells, row = "", 2
        for i, day in enumerate(week):
            cls = "dn" + ("" if day.month == m else " out") + (" today" if day == today() else "") + (" sel" if day == sel else "")
            cells += f'<div class="{cls}" style="grid-column:{i + 1};grid-row:1"><span>{day.day}</span></div>'
        for e in spans:
            d0, d1 = dparse(e["date"]), dparse(e["end"])
            if d1 < ws or d0 > we:
                continue
            s, en = max(d0, ws), min(d1, we)
            bg, fg = ev_color(e)
            edge = ("border-top-left-radius:0;border-bottom-left-radius:0;" if d0 < ws else "") \
                + ("border-top-right-radius:0;border-bottom-right-radius:0;" if d1 > we else "")
            cells += (f'<div class="span" style="grid-column:{(s - ws).days + 1}/span {(en - s).days + 1};grid-row:{row};'
                      f'background:{bg};color:{fg};{edge}">{cal_text(e)}</div>')
            row += 1
        for i, day in enumerate(week):
            items = [e for e in events_on(day, include_classes=show_cls) if not is_span(e)]
            chips = ""
            for e in items[:3]:
                bg, fg = ev_color(e)
                done = "text-decoration:line-through;opacity:.55;" if e["status"] == "완료" and e["category"] in ("과제", "시험") else ""
                chips += f'<span class="e" style="background:{bg};color:{fg};{done}"><span>{cal_text(e)}</span></span>'
            if len(items) > 3:
                chips += f'<div class="more">+{len(items) - 3}개 더</div>'
            cells += f'<div class="stack{"" if day.month == m else " out"}" style="grid-column:{i + 1};grid-row:{row}">{chips}</div>'
        out += f'<div class="cm-wk">{cells}</div>'
    return out + "</div>"


def week_html(sel, show_cls):
    ws = sel - timedelta(days=sel.weekday())
    out = '<div class="cm-week">'
    for i in range(7):
        day = ws + timedelta(days=i)
        cls = "col" + (" today" if day == today() else "") + (" sel" if day == sel else "")
        body = ""
        for e in events_on(day, include_classes=show_cls):
            bg, fg = ev_color(e)
            sub = (e["course"] if e["course"] and e["category"] != "수업" else "") or e["location"]
            body += (f'<div class="w" style="background:{bg};color:{fg}"><small>{esc(tlabel(e))}</small>'
                     f'<b>{ICON.get(e["category"], "")} {esc(e["title"])}</b>'
                     + (f'<span>{esc(sub)}</span>' if sub else "") + "</div>")
        out += (f'<div class="{cls}"><div class="hd">{DAYS[i]} <b>{day.day}</b></div>'
                + (body or '<div class="none">일정 없음</div>') + "</div>")
    return out + "</div>"


def task_detail(e, where):
    """과제·시험 하나에 대해 남은 기간, 진행 상황, 추천 계획, 용어, 시작 버튼을 한곳에 보여 준다."""
    ss = st.session_state
    d = dparse(e["date"])
    n = (d - today()).days
    cls = "done" if e["status"] == "완료" else ("hot" if n <= 1 else "")
    plan = plan_for(e)
    done = ss.plan_done.setdefault(e["id"], [False] * len(plan))
    if len(done) != len(plan):
        done = ss.plan_done[e["id"]] = [False] * len(plan)
    todo = next((s for (_, s), ok in zip(plan, done) if not ok), "")
    H(f'<div class="cm-detail"><div class="top">{chip(e["category"])} {cchip(e["course"])}'
      f'<span class="cm-dday {cls}">{dday(d)}</span></div>'
      f'<div class="b">{esc(e["title"])}</div>'
      f'<div class="s">{fmt_date(d)} {esc(tlabel(e))} 마감 · {esc(e["status"])} · 계획 {sum(done)}/{len(plan)}단계</div>'
      + (f'<div class="now">오늘 할 일: {esc(todo)}</div>' if todo and e["status"] != "완료" else "") + "</div>")
    if e["status"] != "완료":
        if st.button("AI와 같이 시작하기" if e["status"] == "시작 전" else "AI와 이어서 하기",
                     key=f"go_{where}_{e['id']}", type="primary", width="stretch"):
            start_study(e)
            st.rerun()
    with st.expander("추천 학습 계획", expanded=False):
        for i, (when, s) in enumerate(plan):
            done[i] = st.checkbox(f"{when.month}/{when.day} · {s}", value=done[i], key=f"pl_{where}_{e['id']}_{i}")
    terms = [x for x in ss.notes if x["course"] and x["course"] == e["course"]]
    mats = materials_for(e["course"])
    with st.expander(f"강의자료 {len(mats)}개 · 용어 {len(terms)}개", expanded=False):
        if e["details"]:
            st.caption(e["details"])
        for m in mats[:4]:
            st.markdown(f"**{m['title']}**: {m['summary'][:160]}")
        for x in terms[:8]:
            st.markdown(f"**{x['ko']}**" + (f" ({x['tr']})" if x["tr"] else "") + (f": {x['summary']}" if x["summary"] else ""))
        if not mats and not terms:
            st.caption("이 과목으로 모은 강의자료와 용어가 아직 없어요. 노트 메뉴에서 올리거나 대화에서 물어보면 여기에 모여요.")


def event_editor(e, where):
    ss = st.session_state
    with st.popover("수정"):
        with st.form(f"ed_{where}_{e['id']}"):
            title = st.text_input("일정 이름", value=e["title"])
            day = st.date_input("날짜", value=dparse(e["date"]) or today())
            tm = st.text_input("시간", value=e["time"], placeholder="예: 23:59 (비우면 미정)")
            cats = ["과제", "시험", "팀플", "기타"]
            cat = st.selectbox("구분", cats, index=cats.index(e["category"]) if e["category"] in cats else 3)
            opts = ["미지정"] + courses()
            course = st.selectbox("과목", opts, index=opts.index(e["course"]) if e["course"] in opts else 0)
            status = st.selectbox("진행 상태", STATUS, index=STATUS.index(e["status"]) if e["status"] in STATUS else 0)
            det = st.text_area("메모", value=e["details"], height=70)
            if st.form_submit_button("저장", type="primary"):
                e.update(title=title.strip() or e["title"], date=day.isoformat(),
                         time=(_hhmm(tm) or parse_time(tm)[0]) if tm.strip() else "", category=cat,
                         course="" if course == "미지정" else course, status=status, details=det.strip())
                ss.cal_jump = day
                st.rerun()
        if st.button("이 일정 삭제", key=f"del_{where}_{e['id']}"):
            ss.events = [x for x in ss.events if x["id"] != e["id"]]
            st.rerun()


def page_calendar():
    ss = st.session_state
    if isinstance(ss.get("cal_jump"), date):
        ss.cal_sel = ss.cal_jump
    ss.cal_jump = None
    if not isinstance(ss.get("cal_sel"), date):
        ss.cal_sel = today()
    sel = ss.cal_sel
    y, m = sel.year, sel.month
    week = ss.get("cal_view") == "주간"
    ws = sel - timedelta(days=sel.weekday())
    we = ws + timedelta(days=6)
    title = f'{ws.month}월 {ws.day}일 <mark>~ {we.month}월 {we.day}일</mark>' if week else f'{y}년 <mark>{m}월</mark>'
    H(f'<h1 class="cm-h1">{title}</h1>')
    a, b, c, d, e5, _ = st.columns([1, 1, 1, 2, 1.8, 2.2])
    a.button("이전", on_click=cal_move, args=(-1,), width="stretch")
    b.button("오늘", on_click=cal_today, width="stretch")
    c.button("다음", on_click=cal_move, args=(1,), width="stretch")
    d.radio("보기", ["월간", "주간"], horizontal=True, key="cal_view", label_visibility="collapsed")
    show_cls = e5.toggle("수업도 표시", value=False, key="cal_cls")
    grid, side = st.columns([8, 3.6], gap="large")
    with grid:
        H(week_html(sel, show_cls) if week else month_html(y, m, show_cls, sel))
        names = [n for n in courses()]
        H('<div class="cm-legend">' + "".join(cchip(n) for n in names)
          + f'<span class="cm-chip" style="background:{ACAD[0]};color:{ACAD[1]}">학사일정</span>'
          + '<span class="sep"></span>' + "".join(chip(x) for x in CATS) + "</div>")
        H('<p class="cm-note">색은 과목, 아이콘은 일정 종류예요. 오른쪽에서 날짜를 고르면 그날 일정을 자세히 보고 고칠 수 있어요.</p>')
    with side:
        st.date_input("날짜 선택", key="cal_sel")
        H(f'<div class="cm-h2">{fmt_date(sel)}</div>')
        items = events_on(sel)
        if not items:
            H('<div class="cm-empty">이 날은 일정이 없어요.</div>')
        for ev in items:
            if ev["category"] in ("과제", "시험") and not ev["weekly"]:
                task_detail(ev, "cal")
                event_editor(ev, "cal")
            else:
                H(day_row(ev))
                if not ev["weekly"] and ev["category"] != "학사":
                    event_editor(ev, "cal")
        st.write("")
        with st.expander("일정 직접 추가"):
            with st.form("add_ev", clear_on_submit=True):
                title = st.text_input("일정 이름")
                cat = st.selectbox("구분", CATS[:3] + ["기타"])
                opts = ["미지정"] + courses()
                course = st.selectbox("과목", opts)
                tm = st.text_input("시간", placeholder="예: 14:30 (비우면 미정)")
                det = st.text_area("메모", height=70)
                if st.form_submit_button("추가", type="primary") and title.strip():
                    ss.events.append(new_event(title.strip(), cat, sel,
                                               time=(_hhmm(tm) or parse_time(tm)[0]) if tm.strip() else "",
                                               course="" if course == "미지정" else course, details=det.strip()))
                    st.rerun()
        st.download_button("캘린더 파일(.ics) 내려받기", data=ics_text().encode("utf-8"),
                           file_name="mate.ics", mime="text/calendar", width="stretch")


# ─────────────────────────────────────────────────────────────
# 화면: 시간표
# ─────────────────────────────────────────────────────────────
def _mins(s):
    try:
        h, m = str(s).split(":")
        return int(h) * 60 + int(m)
    except Exception:
        return None


def page_timetable():
    cls = [e for e in st.session_state.events if e["category"] == "수업" and e["weekly"]]
    online = [e for e in st.session_state.events if e["category"] == "수업" and not e["weekly"] and not e["date"]]
    H('<h1 class="cm-h1">이번 학기 <mark>시간표</mark></h1>'
      '<p class="cm-lead">캡처에서 읽어 온 수업이 매주 반복 일정으로 등록돼 있어요. 과목 색은 캘린더와 과제 화면에서도 똑같이 쓰여요.</p>')
    if not cls and not online:
        cheer("등록된 수업이 없어요", "설정에서 처음부터 다시 시작하면 시간표를 등록할 수 있어요.")
        return
    names = courses()
    starts = [_mins(e["time"]) for e in cls if _mins(e["time"]) is not None]
    ends = [_mins(e["end_time"]) for e in cls if _mins(e["end_time"]) is not None]
    h0 = min(9, (min(starts) // 60) if starts else 9)
    h1 = max(18, -(-max(ends) // 60) if ends else 18)
    wd = today().weekday()
    out = '<div class="cm-tt"><div class="hd"></div>' + "".join(
        f'<div class="hd{" on" if i == wd else ""}">{DAYS[i]}</div>' for i in range(5))
    out += '<div class="hours">' + "".join(f"<div>{h}</div>" for h in range(h0, h1)) + "</div>"
    for i in range(5):
        blocks = ""
        for e in cls:
            d0 = dparse(e["date"])
            s, en = _mins(e["time"]), _mins(e["end_time"])
            if not d0 or d0.weekday() != i or s is None:
                continue
            en = en if en and en > s else s + 60
            bg, fg = ev_color(e)
            blocks += (f'<div class="blk" style="top:{s - h0 * 60}px;height:{en - s - 3}px;background:{bg};color:{fg}">'
                       f'<b>{esc(e["title"])}</b><span>{esc(e["time"])}~{esc(e["end_time"])} {esc(e["location"])}</span></div>')
        out += f'<div class="col" style="height:{(h1 - h0) * 60}px">{blocks}</div>'
    H(out + "</div>")
    if online:
        H('<div class="cm-h2" style="margin-top:20px">온라인 강의</div>' + "".join(
            f'<div class="cm-row"><div class="bar" style="background:{ev_color(e)[1]}"></div>'
            f'<div><div class="b">{esc(e["title"])}</div><div class="s">정해진 시간 없이 듣는 강의</div></div></div>'
            for e in online))
    st.write("")
    total = sum((_mins(e["end_time"]) or 0) - (_mins(e["time"]) or 0) for e in cls)
    H(f'<p class="cm-note">{len(names)}과목, 주 {len(cls)}회, 주당 수업 {total // 60}시간 {total % 60:02d}분</p>')


# ─────────────────────────────────────────────────────────────
# 화면: 과제·시험
# ─────────────────────────────────────────────────────────────
def task_card(e):
    d = dparse(e["date"])
    n = (d - today()).days
    cls = "done" if e["status"] == "완료" else ("hot" if n <= 1 else "")
    bg, fg = ev_color(e)
    track = ""
    if e["status"] != "완료":
        seg = ""
        for k in (3, 2, 1, 0):
            seg += f'<i class="{"now" if n == k else ("on" if n < k else "")}" title="{STAGES[k][0]}: {STAGES[k][1]}"></i>'
        track = f'<div class="cm-track">{seg}</div>'
    H(f'<div class="cm-task" style="border-left:6px solid {fg}"><div class="top"><span>{chip(e["category"])} {cchip(e["course"])}</span>'
      f'<span class="cm-dday {cls}">{dday(d)}</span></div>'
      f'<div class="b">{esc(e["title"])}</div>'
      f'<div class="s">{fmt_date(d)} {esc(tlabel(e))}</div>{track}</div>')
    a, b, c = st.columns([1, 1.2, 0.7])
    if e["status"] == "시작 전":
        if a.button("시작", key="s_" + e["id"], width="stretch"):
            e["status"] = "진행 중"
            st.rerun()
    elif e["status"] == "진행 중":
        if a.button("완료", key="d_" + e["id"], width="stretch"):
            e["status"] = "완료"
            st.session_state.praise = e["title"]
            st.rerun()
    else:
        if a.button("되돌리기", key="u_" + e["id"], width="stretch"):
            e["status"] = "진행 중"
            st.rerun()
    if e["status"] != "완료":
        if b.button("같이 하기", key="g_" + e["id"], width="stretch"):
            start_study(e)
            st.rerun()
    with c.popover("⋯"):
        st.caption(e["details"] or "메모가 없어요.")
        st.caption(f"등록 경로: {e['source']}")
        if st.button("캘린더에서 보기", key="c_" + e["id"]):
            st.session_state.cal_jump = d
            go("캘린더")
            st.rerun()
        if st.button("삭제", key="x_" + e["id"]):
            st.session_state.events = [x for x in st.session_state.events if x["id"] != e["id"]]
            st.rerun()


def page_tasks():
    items = todo_items()
    left = len([e for e in items if e["status"] != "완료"])
    H(f'<h1 class="cm-h1">끝내야 할 일 <mark>{left}개</mark></h1>'
      '<p class="cm-lead">막대 네 칸은 마감 3일 전, 2일 전, 1일 전, 당일 알림이에요. 지나간 알림은 파란색, 오늘 알림은 분홍색으로 보여요. 카드 왼쪽 색은 과목 색이에요.</p>')
    if not items:
        cheer("등록된 과제나 시험이 없어요", "대화 화면에서 말로 알려 주면 여기에 모여요.")
        return
    cols = st.columns(3, gap="medium")
    for col, status in zip(cols, STATUS):
        group = [e for e in items if e["status"] == status]
        with col:
            H(f'<div class="cm-colhd">{status} <em>{len(group)}</em></div>')
            if not group:
                H('<div class="cm-empty">비어 있어요.</div>')
            for e in group:
                task_card(e)


def del_note(nid):
    st.session_state.notes = [n for n in st.session_state.notes if n["id"] != nid]


def review_notes():
    ask("용어 노트에 모아 둔 용어로 복습 퀴즈를 하나씩 내 줘")
    st.session_state.page = "대화"


def page_notes():
    ss = st.session_state
    notes = ss.notes
    k = lang_key()
    H(f'<h1 class="cm-h1">용어 노트 <mark>{len(notes)}개</mark></h1>'
      '<p class="cm-lead">대화에서 물어본 전공 용어가 과목별로 모여요. 시험 전에 여기서 한 번에 복습해요.</p>')
    if not notes:
        cheer("아직 모은 용어가 없어요", "대화에서 “경로 갈등이 무슨 뜻이야?”처럼 물어보면 여기에 자동으로 모여요.")
    else:
        groups = []
        for n in notes:
            g = n["course"] or "과목 미지정"
            if g not in groups:
                groups.append(g)
        a, b, c = st.columns([2, 3, 2])
        pick = a.selectbox("과목", ["전체"] + groups)
        q = b.text_input("찾기", placeholder="용어나 뜻으로 찾기")
        if ai_ready():
            c.write("")
            c.button("AI와 복습 퀴즈", on_click=review_notes, type="primary", width="stretch")
        for g in groups:
            if pick != "전체" and pick != g:
                continue
            rows = [n for n in notes if (n["course"] or "과목 미지정") == g
                    and (not q.strip() or q.strip().lower() in (n["ko"] + n["tr"] + n["summary"]).lower())]
            if not rows:
                continue
            H(f'<div class="cm-h2" style="margin-top:18px">{cchip(g) or esc(g)} <span class="cm-note">{len(rows)}개</span></div>')
            for n in rows:
                _, gl = glossary_entry(n["ko"])
                tr = (gl["t"]["en"] if k == "ko" else gl["t"][k]) if gl else n["tr"]
                summary = gl["d"][k] if gl else n["summary"]
                x, y = st.columns([12, 1])
                x.markdown(f'<div class="cm-term"><span class="b">{esc(n["ko"])}</span>'
                           + (f'<span class="o">{esc(tr)}</span>' if tr else "")
                           + (f'<p>{esc(summary)}</p>' if summary else "") + "</div>", unsafe_allow_html=True)
                y.button("✕", key="nd_" + n["id"], on_click=del_note, args=(n["id"],), help="노트에서 지우기")
    with st.expander("용어 직접 추가"):
        with st.form("add_note", clear_on_submit=True):
            ko = st.text_input("용어 (한국어)")
            tr = st.text_input("번역어나 원어", placeholder="예: Channel conflict")
            opts = ["미지정"] + courses()
            course = st.selectbox("과목", opts)
            summary = st.text_area("뜻", height=70)
            if st.form_submit_button("추가", type="primary") and ko.strip():
                add_note(ko, tr, "" if course == "미지정" else course, summary)
                st.rerun()


def _segments(raw):
    """AI가 준 스크립트 구간을 [["00:00", "문장"], ...] 형태로 다듬는다."""
    out = []
    for s in raw or []:
        if isinstance(s, dict):
            t, x = str(s.get("t") or s.get("time") or "").strip(), str(s.get("text") or s.get("s") or "").strip()
        elif isinstance(s, (list, tuple)) and len(s) >= 2:
            t, x = str(s[0]).strip(), str(s[1]).strip()
        else:
            continue
        if x:
            out.append([t[:8], x[:600]])
    return out[:160]


def add_material(title, course="", summary="", points=None, source="", kind="자료", transcript=None,
                 body="", terms=None, length=""):
    title = str(title or "").strip()[:60] or "제목 없는 노트"
    m = {"id": uid(), "title": title, "course": str(course or "").strip(),
         "summary": str(summary or "").strip()[:900],
         "points": [str(x).strip()[:200] for x in (points or []) if str(x).strip()][:8],
         "source": str(source or "")[:80], "at": today().isoformat(),
         "kind": kind if kind in KINDS else "자료", "transcript": _segments(transcript),
         "body": str(body or "").strip()[:20000], "terms": [str(t).strip()[:40] for t in (terms or []) if str(t).strip()][:12],
         "length": str(length or "")[:12], "memo": "", "chat": [], "quiz": []}
    st.session_state.materials.insert(0, m)
    return m


KINDS = {"녹음": ("🎙️", "#FFF4D6"), "자료": ("📄", "#EEF0FF"), "글": ("✏️", "#E8F6EF")}


def mkind(m):
    return m.get("kind") if m.get("kind") in KINDS else "자료"


def get_material(mid):
    return next((x for x in st.session_state.materials if x["id"] == mid), None)


def open_note(mid):
    go("노트보기", note_id=mid)


def materials_for(course):
    return [m for m in st.session_state.materials if course and m["course"] == course]


def read_material(data=None, mime="", text="", course=""):
    """강의자료를 읽어 요약, 핵심, 전공 용어를 뽑는다. (결과, 오류문구)"""
    lang = st.session_state.profile.get("lang", "한국어")
    k = LANGS.get(lang, "ko")
    prompt = (f"이것은 대학 강의자료다. 학생이 나중에 복습할 수 있게 정리해 JSON 객체 하나로만 답하라. 모든 설명은 {lang}로 쓴다. "
              "자료에 없는 내용은 지어내지 않는다. 키: "
              '"title"(자료 제목, 30자 이내), '
              f'"course"(다음 수강 과목 중 해당하는 이름 그대로: {", ".join(courses()) or "없음"}. 모르면 ""), '
              '"summary"(전체 내용을 서너 문장으로 요약), '
              '"points"(시험이나 과제에 중요한 핵심 내용 3~6개, 각 한 문장), '
              '"terms"(자료에 나온 전공 용어 최대 6개. 각 항목은 "ko"(한국어 용어), '
              f'"translated"({"영어 원어" if k == "ko" else lang + " 번역어"}), "summary"({lang}로 한 문장 뜻풀이)). '
              "전공 용어의 번역은 그 분야의 표준 용어를 쓴다."
              + (f" 사용자가 고른 과목은 {course}이다." if course else ""))
    parts = []
    if data:
        data, mime = shrink_image(data, mime)
        parts.append({"inline_data": {"mime_type": mime or "application/pdf", "data": base64.b64encode(data).decode()}})
    if text.strip():
        parts.append({"text": "강의자료 본문:\n" + text.strip()[:30000]})
    parts.append({"text": prompt})
    out, err = gemini_text({"contents": [{"parts": parts}],
                            "generationConfig": {"temperature": 0.2, "responseMimeType": "application/json"}}, budget=90)
    if err:
        return None, err
    res = _loose_json(out)
    if isinstance(res, list):
        res = next((x for x in res if isinstance(x, dict)), None)
    if not isinstance(res, dict) or not (res.get("summary") or res.get("points")):
        return None, "자료에서 정리할 내용을 찾지 못했어요. 글자가 잘 보이는 파일인지 확인해 주세요."
    return res, ""


def save_material(res, course="", title="", source=""):
    """읽은 결과를 강의자료와 용어 노트에 넣는다."""
    names = courses()
    c = course or str(res.get("course") or "").strip()
    if c and c not in names:
        c = find_course(c)[0] or c
    terms = [tm for tm in (res.get("terms") or [])[:8] if isinstance(tm, dict) and str(tm.get("ko") or "").strip()]
    m = add_material(title or res.get("title"), c, res.get("summary"), res.get("points"), source,
                     kind=res.get("kind") or ("녹음" if res.get("segments") else "자료"),
                     transcript=res.get("segments"), body=res.get("body", ""),
                     terms=[tm["ko"] for tm in terms], length=res.get("duration", ""))
    for tm in terms:
        add_note(tm.get("ko"), tm.get("translated"), c, tm.get("summary"))
    return m


def del_material(mid):
    st.session_state.materials = [m for m in st.session_state.materials if m["id"] != mid]


def study_material(mid):
    m = next((x for x in st.session_state.materials if x["id"] == mid), None)
    if m:
        ask(f"‘{m['title']}’ 자료로 공부할래. 핵심부터 차근차근 설명해 줘")
        st.session_state.page = "대화"


AUDIO_TYPES = ["mp3", "m4a", "wav", "webm", "ogg", "aac", "flac"]
AUDIO_MIME = {"mp3": "audio/mpeg", "m4a": "audio/mp4", "wav": "audio/wav", "webm": "audio/webm",
              "ogg": "audio/ogg", "aac": "audio/aac", "flac": "audio/flac"}


def audio_mime(name, given=""):
    ext = str(name or "").rsplit(".", 1)[-1].lower()
    return AUDIO_MIME.get(ext) or (given if str(given).startswith("audio/") else "audio/wav")


def read_lecture(data, mime, course=""):
    """강의 녹음을 받아 스크립트(시간 표시), 요약, 핵심, 용어를 만든다. (결과, 오류문구)"""
    lang = st.session_state.profile.get("lang", "한국어")
    k = LANGS.get(lang, "ko")
    prompt = ("이것은 한국 대학 강의 녹음이다. 들리는 말을 그대로 받아 적고, 복습용 노트를 만들어 JSON 객체 하나로만 답하라. "
              "들리지 않는 내용은 지어내지 않는다. 키: "
              '"title"(강의 주제, 30자 이내), '
              f'"course"(다음 수강 과목 중 해당하는 이름 그대로: {", ".join(courses()) or "없음"}. 모르면 ""), '
              '"duration"(녹음 길이 "MM:SS"), '
              '"segments"(받아 적은 스크립트. 15~40초 분량의 말 덩어리마다 {"t":"MM:SS"(그 덩어리가 시작하는 시각), "text":"받아 적은 문장"}. '
              '말버릇과 반복은 덜어내되 내용은 바꾸지 않는다. 최대 150개), '
              f'"summary"({lang}로 서너 문장 요약), "points"({lang}로 시험에 나올 만한 핵심 3~6개, 각 한 문장), '
              '"terms"(강의에 나온 전공 용어 최대 8개. 각 항목은 "ko"(한국어 용어), '
              f'"translated"({"영어 원어" if k == "ko" else lang + " 번역어"}), "summary"({lang}로 한 문장 뜻풀이)). '
              "교수가 '시험에 나온다', '중요하다'고 강조한 내용은 points에 꼭 넣는다."
              + (f" 사용자가 고른 과목은 {course}이다." if course else ""))
    body = {"contents": [{"parts": [
        {"inline_data": {"mime_type": mime or "audio/wav", "data": base64.b64encode(data).decode()}},
        {"text": prompt}]}],
        "generationConfig": {"temperature": 0.1, "responseMimeType": "application/json"}}
    out, err = gemini_text(body, budget=170)
    if err:
        return None, err
    res = _loose_json(out)
    if isinstance(res, list):
        res = next((x for x in res if isinstance(x, dict)), None)
    if not isinstance(res, dict) or not (res.get("segments") or res.get("summary")):
        return None, "녹음에서 말소리를 찾지 못했어요. 강의 소리가 잘 들리는 파일인지 확인해 주세요."
    res["kind"] = "녹음"
    return res, ""


def sample_lecture():
    """AI 키가 없을 때 보여 줄 예시 강의 녹음 노트."""
    seg = [
        ("00:00", "자, 지난주에 유통경로의 구조를 봤죠. 오늘은 경로 구성원들 사이에서 생기는 문제, 경로 갈등을 다룹니다."),
        ("00:21", "경로 갈등은 경로 구성원끼리 목표나 역할이 어긋나서 생기는 마찰이에요. 제조업체와 대리점, 본사와 가맹점 사이에서 자주 생기죠."),
        ("00:48", "예를 들어 한 화장품 브랜드가 자사 온라인몰에서 대리점보다 싸게 팔기 시작하면, 대리점 입장에서는 손님을 뺏기는 거예요. 이게 대표적인 수직적 갈등입니다."),
        ("01:19", "같은 단계에 있는 구성원끼리, 예를 들어 대리점과 대리점이 지역을 두고 다투는 건 수평적 갈등이라고 부릅니다. 이 두 가지 구분은 시험에 꼭 나와요."),
        ("01:52", "갈등이 왜 생기느냐. 크게 세 가지예요. 목표가 다르거나, 영역이 겹치거나, 같은 상황을 서로 다르게 인식할 때."),
        ("02:20", "그럼 어떻게 줄이느냐. 첫 번째 방법이 수직적 마케팅 시스템, VMS예요. 생산자, 도매상, 소매상이 하나의 체계처럼 움직이게 만드는 거죠."),
        ("02:51", "VMS는 다시 기업형, 계약형, 관리형으로 나뉘어요. 프랜차이즈가 계약형의 대표 사례입니다."),
        ("03:18", "두 번째는 요즘 많이 쓰는 옴니채널 전략이에요. 온라인과 오프라인을 경쟁 관계로 두지 않고, 하나의 경험으로 연결하는 겁니다."),
        ("03:47", "예를 들면 온라인에서 주문하고 가까운 매장에서 찾아가게 하면, 매장도 매출을 나눠 갖게 되니까 갈등이 줄어들죠."),
        ("04:15", "다음 주 중간보고서는 국내 기업 하나를 골라서, 어떤 갈등이 있었고 어떻게 해결했는지 분석해 오면 됩니다. 오늘 배운 수직적, 수평적 구분을 꼭 써 주세요."),
    ]
    return {"kind": "녹음", "title": "9주차 경로 갈등과 해결 전략", "course": "유통경로관리", "duration": "04:38",
            "segments": [{"t": t, "text": x} for t, x in seg],
            "summary": "경로 갈등은 경로 구성원 사이에서 목표·영역·인식이 어긋나 생기는 마찰이다. "
                       "같은 단계 사이의 수평적 갈등과 다른 단계 사이의 수직적 갈등으로 나뉜다. "
                       "해결 방법으로 수직적 마케팅 시스템(VMS)과 옴니채널 전략을 다뤘다.",
            "points": ["수직적 갈등과 수평적 갈등의 구분은 시험에 꼭 나온다고 강조함",
                       "갈등의 원인: 목표 불일치, 영역 중복, 인식 차이",
                       "VMS는 기업형·계약형·관리형으로 나뉘고, 프랜차이즈는 계약형",
                       "옴니채널은 온·오프라인을 하나의 경험으로 연결해 갈등을 줄인다",
                       "중간보고서: 국내 기업 하나의 갈등 사례와 해결 방식을 분석"],
            "terms": [{"ko": "경로 갈등", "translated": "Channel conflict", "summary": "경로 구성원끼리 목표나 역할이 어긋나 생기는 마찰."},
                      {"ko": "수직적 마케팅 시스템", "translated": "Vertical marketing system (VMS)", "summary": "생산자·도매상·소매상이 하나의 체계처럼 통합되어 움직이는 경로 구조."},
                      {"ko": "옴니채널", "translated": "Omnichannel", "summary": "온·오프라인 채널을 하나로 연결해 같은 경험을 주는 전략."}]}


def sample_materials():
    """예시 프로필로 둘러볼 때 노트 화면이 비어 보이지 않게 넣는 예시 노트."""
    ss = st.session_state
    lec = sample_lecture()
    save_material(lec, lec["course"], lec["title"], "9주차_강의녹음.m4a")
    m = save_material({"title": "관여도와 구매 의사결정", "course": "소비자행동론",
                       "summary": "관여도는 소비자가 제품이나 구매에 느끼는 개인적 중요성의 정도다. "
                                  "고관여 구매는 정보 탐색과 대안 평가가 길고, 저관여 구매는 습관이나 단서에 기대는 경향이 있다. "
                                  "구매 후 인지 부조화를 줄이려는 행동도 고관여 구매에서 더 크게 나타난다.",
                       "points": ["관여도에 따라 의사결정 단계의 깊이가 달라진다", "고려상표군은 실제로 비교하는 브랜드 묶음",
                                  "구매 후 인지 부조화는 고관여·고가 제품에서 크다"],
                       "terms": [{"ko": "관여도", "translated": "Involvement", "summary": "구매 결정에 느끼는 개인적 중요성과 관심의 정도."},
                                 {"ko": "고려상표군", "translated": "Consideration set", "summary": "구매할 때 실제로 비교하는 브랜드 묶음."},
                                 {"ko": "인지 부조화", "translated": "Cognitive dissonance", "summary": "구매 후 선택이 옳았는지 불안해하는 심리적 불편함."}]},
                      "소비자행동론", "", "7주차_강의자료.pdf")
    m["at"] = (today() - timedelta(days=6)).isoformat()
    w = add_material("설문 문항 만들 때 주의할 점", "마케팅조사론",
                     "한 문항에 두 가지를 묻지 않기, 유도 질문 피하기, 리커트 척도 단계 통일하기.",
                     ["이중 질문(double-barreled) 피하기", "척도는 5점 또는 7점으로 통일"], "직접 쓴 필기", kind="글",
                     body="설문 문항 체크리스트\n\n1. 한 문항에 한 가지만 묻는다.\n2. '~하지 않습니까?' 같은 유도 질문을 피한다.\n"
                          "3. 리커트 척도는 5점 또는 7점으로 통일한다.\n4. 민감한 질문은 뒤쪽에 둔다.",
                     terms=["리커트 척도", "타당도", "신뢰도"])
    w["at"] = (today() - timedelta(days=2)).isoformat()
    ss.materials.sort(key=lambda x: x["at"], reverse=True)


# ── 노트 화면 공용 ───────────────────────────────────────
def note_terms(m):
    """노트에 딸린 용어: 저장된 용어 이름 → (번역어, 뜻)."""
    k = lang_key()
    out = []
    for ko in m.get("terms") or []:
        _, g = glossary_entry(ko)
        if g:
            out.append((ko, g["t"]["en"] if k == "ko" else g["t"][k], g["d"][k]))
            continue
        n = next((x for x in st.session_state.notes if x["ko"].replace(" ", "") == ko.replace(" ", "")), None)
        out.append((ko, n["tr"] if n else "", n["summary"] if n else ""))
    return out


def highlight(text, words):
    t = esc(text)
    for w in sorted({w for w in words if w}, key=len, reverse=True):
        t = t.replace(esc(w), f"<mark>{esc(w)}</mark>")
    return t


def note_text(m):
    if m.get("transcript"):
        return "\n".join(f"[{t}] {x}" for t, x in m["transcript"])
    return m.get("body") or m.get("summary", "")


def note_export(m):
    lines = [m["title"], f'{m.get("course") or "과목 미지정"} · {m["at"]} · {m.get("source", "")}', "",
             "[요약]", m.get("summary", ""), "", "[핵심]"] + [f"- {p}" for p in m.get("points", [])]
    terms = note_terms(m)
    if terms:
        lines += ["", "[키워드]"] + [f"- {ko}" + (f" ({tr})" if tr else "") + (f": {d}" if d else "") for ko, tr, d in terms]
    if m.get("memo"):
        lines += ["", "[내 메모]", m["memo"]]
    body = note_text(m)
    if body and body != m.get("summary"):
        lines += ["", "[스크립트]" if m.get("transcript") else "[원문]", body]
    return "\n".join(lines)


def note_answer(m, q):
    """노트 내용만 근거로 질문에 답한다. AI가 없으면 스크립트에서 관련 구간을 찾아 보여 준다."""
    if ai_ready():
        lang = st.session_state.profile.get("lang", "한국어")
        prompt = (f"너는 대학생의 복습을 돕는 mate다. 아래 노트 내용만 근거로 {lang}로 짧고 정확하게 답한다. "
                  "노트에 없는 내용이면 노트에는 없다고 먼저 말하고, 일반적인 설명을 덧붙일 때는 그렇다고 밝힌다. "
                  "스크립트에서 근거가 된 부분이 있으면 끝에 시각을 [MM:SS] 형태로 적는다. 제목 기호(#)와 표는 쓰지 않는다.\n\n"
                  f"[노트 제목] {m['title']} ({m.get('course') or '과목 미지정'})\n[요약] {m.get('summary', '')}\n"
                  "[핵심] " + " / ".join(m.get("points", [])) + f"\n[본문]\n{note_text(m)[:24000]}\n\n[질문] {q}")
        text, err = gemini_text({"contents": [{"parts": [{"text": prompt}]}],
                                 "generationConfig": {"temperature": 0.3}}, budget=45)
        if text:
            return text
        return f"AI 답변을 받지 못했어요. {err}"
    words = [w for w in re.findall(r"[가-힣A-Za-z]{2,}", q) if w not in ("무엇", "뭐야", "설명", "알려", "어떻게", "정리")]
    stems = [w[:-1] if len(w) > 2 and w[-1] in "은는이가을를에의도" else w for w in words]
    hits = []
    for t, x in (m.get("transcript") or [[None, s] for s in re.split(r"\n+", m.get("body") or m.get("summary", "")) if s.strip()]):
        score = sum(1 for w in stems if w in x)
        if score:
            hits.append((score, t, x))
    hits.sort(key=lambda h: -h[0])
    if not hits:
        return "노트에서 관련된 내용을 찾지 못했어요. 다른 낱말로 물어보거나, AI 키를 연결하면 더 자세히 답할 수 있어요."
    return "노트에서 찾은 부분이에요.\n\n" + "\n".join(
        f"- {('[' + t + '] ') if t else ''}{x}" for _, t, x in hits[:3])


def note_quiz(m):
    """AI로 예상 문제를 만든다. [{"q":..., "a":...}]"""
    lang = st.session_state.profile.get("lang", "한국어")
    prompt = (f"아래 강의 노트로 대학 시험 대비 예상 문제 4개를 {lang}로 만들어 JSON 배열로만 답하라. "
              '각 항목: "q"(문제, 서술형 또는 단답형), "a"(모범 답안 두세 문장), "t"(근거가 된 스크립트 시각 "MM:SS", 없으면 ""). '
              "노트에 없는 내용은 내지 않는다.\n\n" f"[제목] {m['title']}\n[요약] {m.get('summary', '')}\n"
              "[핵심] " + " / ".join(m.get("points", [])) + f"\n[본문]\n{note_text(m)[:20000]}")
    text, err = gemini_text({"contents": [{"parts": [{"text": prompt}]}],
                             "generationConfig": {"temperature": 0.4, "responseMimeType": "application/json"}}, budget=60)
    if err:
        return None, err
    out = _loose_json(text)
    if isinstance(out, dict):
        out = next((v for v in out.values() if isinstance(v, list)), [])
    qs = [{"q": str(x.get("q", "")).strip(), "a": str(x.get("a", "")).strip(), "t": str(x.get("t", "")).strip()}
          for x in out or [] if isinstance(x, dict) and x.get("q")]
    return (qs[:6], "") if qs else (None, "문제를 만들지 못했어요. 한 번 더 눌러 주세요.")


def file_row(m, extra=""):
    icon, bg = KINDS[mkind(m)]
    sub = m.get("summary", "")[:70]
    length = m.get("length") or ""
    return (f'<div class="nm"><div class="ic" style="background:{bg}">{icon}</div><div style="min-width:0">'
            f'<b>{esc(m["title"])}</b><small>{esc(sub)}</small></div></div>'
            f'<div>{cchip(m["course"]) if m.get("course") else "<span class=cm-note>과목 미지정</span>"}</div>'
            f'<div>{esc(m["at"][5:].replace("-", "."))}{(" · " + esc(length)) if length else ""}{extra}</div>')


def note_list(rows, key):
    """다글로식 파일 목록. 행마다 열기 버튼을 둔다."""
    with st.container(key=f"ft_{key}"):
        H('<div class="cm-fh"><div>이름</div><div>과목</div><div>만든 날</div></div>')
        for m in rows:
            a, b = st.columns([12, 1.5], vertical_alignment="center", gap="small")
            a.markdown(f'<div class="cm-fr">{file_row(m)}</div>', unsafe_allow_html=True)
            b.button("열기", key=f"{key}_{m['id']}", on_click=open_note, args=(m["id"],), width="stretch")


# ── 새로 만들기: 녹음·자료·공지·말 ───────────────────────────
HUB = [("녹음", "🎙️", "#FFF4D6", "강의 녹음", "녹음 파일을 올리거나 바로 녹음하면 스크립트와 요약을 만들어요."),
       ("자료", "📄", "#EEF0FF", "강의자료·필기", "PDF, 슬라이드 캡처, 필기를 핵심과 용어로 정리해요."),
       ("공지", "📌", "#FDECEC", "공지 캡처", "과제 공지를 올리면 마감일을 찾아 캘린더에 넣어요."),
       ("말", "💬", "#E8F6EF", "말로 일정 등록", "“금요일까지 보고서”처럼 말하면 일정이 돼요.")]


def pick_hub(k):
    if k == "말":
        go("대화")
        return
    st.session_state.hub = "" if st.session_state.get("hub") == k else k


def finish_note(res, course, title, source):
    m = save_material(res, course, title, source)
    st.session_state.hub = ""
    st.session_state.hub_ver = st.session_state.get("hub_ver", 0) + 1
    open_note(m["id"])
    st.rerun()


def hub_panel():
    ss = st.session_state
    kind = ss.get("hub", "")
    v = ss.get("hub_ver", 0)
    if not kind:
        return
    with st.container(border=True):
        opts = ["자동으로 찾기"] + courses()
        if kind == "녹음":
            H('<div class="cm-h2">강의 녹음으로 노트 만들기</div>')
            t1, t2 = st.tabs(["파일 올리기", "지금 녹음하기"])
            with t1:
                up = st.file_uploader("녹음 파일", type=AUDIO_TYPES, key=f"au_up_{v}", label_visibility="collapsed")
            with t2:
                rec = st.audio_input("마이크로 녹음", key=f"au_rec_{v}", label_visibility="collapsed")
                H('<p class="cm-note">녹음 버튼을 누르고, 끝나면 정지 버튼을 누르세요. 수업 녹음은 교수님 허락을 받고 해 주세요.</p>')
            src = up or rec
            a, b = st.columns(2)
            course = a.selectbox("과목", opts, key=f"au_co_{v}")
            title = b.text_input("노트 이름 (비우면 자동)", key=f"au_ti_{v}", placeholder="예: 9주차 경로 갈등")
            course = "" if course == "자동으로 찾기" else course
            if st.button("스크립트와 요약 만들기", type="primary", key="au_go"):
                if src is None and ai_ready():
                    st.warning("녹음 파일을 올리거나 바로 녹음해 주세요.")
                elif src is not None and len(src.getvalue()) > 19_000_000:
                    st.warning("파일이 19MB를 넘어요. 강의를 30분 정도씩 나눠서 올려 주세요.")
                elif ai_ready():
                    name = getattr(src, "name", "") or "바로 녹음.wav"
                    with st.spinner("녹음을 듣고 받아 적고 있어요. 길이에 따라 1~2분 걸려요."):
                        res, err = read_lecture(src.getvalue(), audio_mime(name, getattr(src, "type", "")), course)
                    if err:
                        st.warning(err)
                    else:
                        finish_note(res, course, title.strip(), name)
                else:
                    res = sample_lecture()
                    res["title"] = title.strip() or res["title"]
                    ss.demo_note = True
                    finish_note(res, course or res["course"], "", (getattr(src, "name", "") if src else "") or "예시 강의 녹음")
            if not ai_ready():
                H('<p class="cm-note">AI 키가 연결되지 않아 녹음을 실제로 듣지는 못해요. 버튼을 누르면 예시 강의로 결과 화면을 보여 드려요.</p>')
        elif kind == "자료":
            H('<div class="cm-h2">강의자료·필기로 노트 만들기</div>')
            up = st.file_uploader("강의자료 파일 (PDF, 이미지)", type=["pdf", "png", "jpg", "jpeg"], key=f"mt_up_{v}")
            text = st.text_area("또는 내용을 붙여 넣기", height=110, key=f"mt_tx_{v}",
                                placeholder="강의 슬라이드나 필기 내용을 붙여 넣어도 돼요.")
            a, b = st.columns(2)
            course = a.selectbox("과목", opts, key=f"mt_co_{v}")
            title = b.text_input("노트 이름 (비우면 자동)", key=f"mt_ti_{v}", placeholder="예: 7주차 관여도")
            course = "" if course == "자동으로 찾기" else course
            if st.button("요약하고 저장", type="primary", key="mt_go"):
                if up is None and not text.strip():
                    st.warning("파일을 올리거나 내용을 붙여 넣어 주세요.")
                elif up is not None and len(up.getvalue()) > 15_000_000:
                    st.warning("파일이 15MB를 넘어요. 더 작은 파일로 올려 주세요.")
                elif ai_ready():
                    with st.spinner("자료를 읽고 정리하고 있어요"):
                        res, err = read_material(up.getvalue() if up is not None else None,
                                                 (getattr(up, "type", "") or "application/pdf") if up is not None else "",
                                                 text, course)
                    if err:
                        st.warning(err)
                    else:
                        res["kind"] = "자료" if up is not None else "글"
                        res["body"] = text.strip()
                        finish_note(res, course, title.strip(), up.name if up is not None else "붙여 넣은 글")
                elif text.strip():
                    m = add_material(title.strip() or text.strip()[:24], course, text.strip()[:300], [], "붙여 넣은 글",
                                     kind="글", body=text.strip())
                    ss.hub, ss.hub_ver = "", v + 1
                    open_note(m["id"])
                    st.rerun()
                else:
                    st.warning("AI 키가 연결되지 않아 파일을 읽을 수 없어요. 내용을 붙여 넣으면 그대로 저장해 드려요.")
        elif kind == "공지":
            H('<div class="cm-h2">공지 캡처로 일정 등록</div>')
            up = st.file_uploader("공지 캡처 (이미지, PDF)", type=["png", "jpg", "jpeg", "pdf"], key=f"nt_up_{v}",
                                  label_visibility="collapsed")
            a, b, _ = st.columns([1.3, 1.3, 3])
            if a.button("일정 찾기", type="primary", key="nt_go", width="stretch"):
                ss.hub, ss.hub_ver = "", v + 1
                if up is not None:
                    say("user", f"첨부: {up.name}")
                    ss.pending = {"text": "", "file": {"data": up.getvalue(), "mime": getattr(up, "type", "") or "image/png",
                                                       "name": up.name}}
                else:
                    ask("이 공지 캡처 등록해 줘", sample=True)
                go("대화")
                st.rerun()
            H('<p class="cm-note">파일 없이 누르면 예시 공지로 보여 드려요. 찾은 일정은 AI 메이트 화면에서 확인한 뒤 등록돼요.</p>')


def take_prompt(prompt):
    """대화 입력(글자·첨부)을 대화에 올린다. 무언가 올렸으면 True."""
    ss = st.session_state
    if not prompt:
        return False
    text = (getattr(prompt, "text", None) or (prompt if isinstance(prompt, str) else "")).strip()
    files = getattr(prompt, "files", None) or []
    if files:
        f = files[0]
        say("user", (text + "\n\n" if text else "") + f"첨부: {f.name}")
        ss.pending = {"text": text, "file": {"data": f.getvalue(), "mime": getattr(f, "type", "") or "image/png", "name": f.name}}
        return True
    if text:
        ask(text)
        return True
    return False


def snooze(key):
    st.session_state.snoozed = f"{today().isoformat()}|{key}"


def suggestion():
    """홈에서 건넬 제안 하나: (말, 버튼 이름, 눌렀을 때 할 일, 구분 키)."""
    ss = st.session_state
    t = today()
    todo = [e for e in todo_items() if e["status"] != "완료" and (dparse(e["date"]) - t).days >= 0]
    todo.sort(key=lambda e: (0 if e["status"] == "진행 중" and (dparse(e["date"]) - t).days <= 3 else 1, e["date"]))
    skip = str(ss.get("snoozed") or "")
    for e in todo:
        if skip == f"{t.isoformat()}|{e['id']}":
            continue
        n = (dparse(e["date"]) - t).days
        name = f"<b>{esc(label(e))}</b>"
        if e["status"] == "진행 중":
            due = {0: "오늘이 마감이라 마지막 검토만 남았어요.", 1: "내일이 마감이에요."}.get(n, f"마감까지 {n}일 남았어요.")
            return f"지난번에 시작한 {name}, 이어서 해 볼까요? {due}", "이어서 하기", ("study", e["id"]), e["id"]
        due = {0: "오늘이 마감인데", 1: "내일이 마감인데"}.get(n, f"마감까지 {n}일 남았는데")
        return f"{name}, {due} 아직 시작 전이에요. 오늘 같이 시작해 볼래요?", "같이 시작하기", ("study", e["id"]), e["id"]
    m = next((x for x in ss.materials if len(x.get("terms") or []) >= 2), None)
    if m and skip != f"{t.isoformat()}|{m['id']}":
        return (f"<b>{esc(m['title'])}</b> 노트, 용어 퀴즈로 5분만 복습해 볼래요?", "복습하기", ("quiz", m["id"]), m["id"])
    return ("급한 일은 없어요. 새로 생긴 과제나 일정이 있으면 아래에 편하게 말해 주세요.", "", None, "")


def run_suggestion(act):
    kind, ref = act
    if kind == "study":
        e = get_event(ref)
        if e:
            start_study(e)
    elif kind == "quiz":
        st.session_state.note_tab = "퀴즈"
        open_note(ref)


def class_rows(day):
    """오늘 수업 목록. 지금 듣는 수업과 다음 수업을 표시한다."""
    cls = [e for e in events_on(day) if e["category"] == "수업"]
    if not cls:
        return '<div class="cm-empty">오늘은 수업이 없어요.</div>'
    cur = now().strftime("%H:%M") if day == today() else ""
    rows, next_marked = "", False
    for e in cls:
        bg, fg = ev_color(e)
        tag, dim = "", ""
        if cur and e["time"] <= cur < (e["end_time"] or "99:99"):
            tag = '<span class="cm-dday hot">지금</span>'
        elif cur and (e["end_time"] or e["time"]) <= cur:
            dim = " style=\"opacity:.45\""
        elif cur and not next_marked:
            tag, next_marked = '<span class="cm-dday">다음 수업</span>', True
        rows += (f'<div class="cm-row"{dim}><div class="t">{esc(e["time"])}</div>'
                 f'<div class="bar" style="background:{fg}"></div><div style="flex:1;min-width:0">'
                 f'<div class="b">{esc(e["title"])}</div>'
                 f'<div class="s">{esc(e["time"])}~{esc(e["end_time"])}{(" · " + esc(e["location"])) if e["location"] else ""}</div></div>{tag}</div>')
    return rows


def chat_pill(text):
    ensure_greeting()
    ask(text)
    go("대화")


def page_home():
    ss = st.session_state
    p = ss.profile
    t = today()
    main, side = st.columns([7, 4], gap="large")

    # ── 오른쪽: AI 메이트 채팅 패널 ─────────────────────
    with side.container(key="h_chat"):
        H(f'<div class="cm-chathd"><img src="{LOGO}" alt=""><b>AI 메이트</b></div>')
        msg, btn, act, key = suggestion()
        H('<div class="cm-chatbody"><div class="cm-chatq">말로 알려 주면<br>일정도 과제도 같이 챙겨요</div>'
          f'<div class="cm-chatsug">{msg}</div></div>')
        if act:
            st.button(btn, key="sg_go", type="primary", on_click=run_suggestion, args=(act,))
        for i, (icon, text) in enumerate([("event_note", "오늘 할 일 정리해 줘"),
                                          ("assignment_late", "마감 가까운 과제 같이 시작할래"),
                                          ("translate", "경로 갈등이 무슨 뜻이야?"),
                                          ("calendar_add_on", "금요일까지 소비자행동론 레포트 제출")]):
            st.button(text, key=f"cp_{i}", icon=f":material/{icon}:", on_click=chat_pill, args=(text,))
        prompt = st.chat_input("일정이나 궁금한 걸 말해 보세요", accept_file=True,
                               file_type=["png", "jpg", "jpeg", "pdf"])
        if prompt:
            ensure_greeting()
            if take_prompt(prompt):
                go("대화")
                st.rerun()

    # ── 왼쪽: 무엇을 시작할까요? ─────────────────────────
    with main.container(key="home"):
        H(f'<div class="cm-crumb">{t.year}년 {t.month}월 {t.day}일 {DAYS[t.weekday()]}요일</div>'
          f'<h1 class="cm-h1 cm-hello">{esc(p["name"])}님, 무엇을 시작할까요?</h1>')

        H('<div class="cm-sec2">기록하기</div>')
        cols = st.columns(3, gap="small")
        for col, (k, icon, bg, name, desc) in zip(cols, [h for h in HUB if h[0] != "말"]):
            with col.container(key=f"qa_{k}"):
                H(f'<div class="cm-src"><div class="ic" style="background:{bg}">{icon}</div>'
                  f'<div><b>{name}</b><span>{desc}</span></div></div>')
                st.button("시작하기", key=f"qb_{k}", on_click=open_new, args=(k,), width="stretch")

        with st.container(key="h_pills"):
            a, b, c, d, e = st.columns([1.1, 1.1, 1.1, 1.1, 1.3], vertical_alignment="center", gap="small")
            a.markdown('<div class="cm-sec2" style="margin:0">바로 가기</div>', unsafe_allow_html=True)
            b.button("캘린더", key="hp_cal", icon=":material/calendar_month:", on_click=go, args=("캘린더",), width="stretch")
            c.button("과제·시험", key="hp_task", icon=":material/task_alt:", on_click=go, args=("과제·시험",), width="stretch")
            d.button("시간표", key="hp_tt", icon=":material/view_week:", on_click=go, args=("시간표",), width="stretch")
            e.button("용어 노트", key="hp_term", icon=":material/bookmark:", on_click=go, args=("용어 노트",), width="stretch")

        # 다가오는 마감 배너
        todo = [x for x in todo_items() if x["status"] != "완료"]
        nxt = next((x for x in todo if (dparse(x["date"]) - t).days >= 0), None)
        with st.container(key="h_banner"):
            a, b = st.columns([5, 1.6], vertical_alignment="center")
            if nxt:
                d = dparse(nxt["date"])
                a.markdown(f'<div class="cm-ban"><span class="cm-dday {"hot" if (d - t).days <= 1 else ""}">{dday(d)}</span>'
                           f'<div><b>{esc(label(nxt))}</b><small>{fmt_date(d)} {esc(tlabel(nxt))} 마감 · {esc(nxt["status"])}</small></div></div>',
                           unsafe_allow_html=True)
                b.button("같이 시작하기" if nxt["status"] == "시작 전" else "이어서 하기", key="hb_go",
                         on_click=start_study, args=(nxt,), width="stretch")
            else:
                a.markdown('<div class="cm-ban"><span class="cm-dday">여유</span><div><b>다가오는 마감이 없어요</b>'
                           '<small>공지를 캡처해 올리면 마감을 캘린더에 넣어 드려요.</small></div></div>', unsafe_allow_html=True)
                b.button("공지 올리기", key="hb_go", on_click=open_new, args=("공지",), width="stretch")

        # 최근 노트
        a, b = st.columns([5, 1], vertical_alignment="center")
        a.markdown('<div class="cm-sec2" style="margin:0">최근 노트</div>', unsafe_allow_html=True)
        b.button("전체보기", key="h_lib", on_click=go, args=("노트",), type="tertiary")
        if ss.materials:
            note_list(ss.materials[:4], "hn")
        else:
            H('<div class="cm-empty">강의를 녹음하거나 자료를 올리면 여기에 노트가 쌓여요.</div>')



def page_new():
    H('<h1 class="cm-h1">새로 만들기</h1>'
      '<p class="cm-lead">무엇을 올릴지 고르세요. 녹음과 자료는 노트가 되고, 공지와 말은 일정이 돼요.</p>')
    ss = st.session_state
    cols = st.columns(4, gap="small")
    for col, (k, icon, bg, name, desc) in zip(cols, HUB):
        with col.container(border=True, key=f"src_{k}"):
            H(f'<div class="cm-src"><div class="ic" style="background:{bg}">{icon}</div>'
              f'<div><b>{name}</b><span>{desc}</span></div></div>')
            on = ss.get("hub") == k
            st.button("선택됨" if on else ("대화 열기" if k == "말" else "선택"), key=f"hub_{k}",
                      on_click=pick_hub, args=(k,), type="primary" if on else "secondary", width="stretch")
    st.write("")
    hub_panel()


def course_meta(course):
    cls = [e for e in st.session_state.events if e["category"] == "수업" and e["course"] == course]
    parts = []
    for e in cls:
        d0 = dparse(e["date"])
        if e["weekly"] and d0:
            parts.append(f'{DAYS[d0.weekday()]} {e["time"]}~{e["end_time"]}')
        elif not d0:
            parts.append("온라인 강의")
    room = next((e["location"] for e in cls if e["location"] and e["location"] != ONLINE), "")
    return ", ".join(parts), room


def page_course():
    ss = st.session_state
    names = courses()
    if not names:
        cheer("등록된 과목이 없어요", "설정에서 처음부터 다시 시작하면 시간표를 등록할 수 있어요.")
        return
    c = ss.get("course_sel") if ss.get("course_sel") in names else names[0]
    ss.course_sel = c
    bg, fg = course_color(c)
    when, room = course_meta(c)
    H(f'<div class="cm-crumb">과목별</div><h1 class="cm-h1"><span class="cm-dot" style="background:{fg}"></span>{esc(c)}</h1>'
      f'<p class="cm-lead">{esc(when) or "수업 시간 미정"}{(" · " + esc(room)) if room else ""}</p>')
    t = today()
    tasks = [e for e in todo_items() if e["course"] == c]
    left_tasks = [e for e in tasks if e["status"] != "완료"]
    mats = materials_for(c)
    terms = [n for n in ss.notes if n["course"] == c]
    left, right = st.columns([6, 5], gap="large")
    with left:
        H(f'<div class="cm-h2">남은 과제·시험 <em>{len(left_tasks)}</em></div>')
        if not left_tasks:
            H('<div class="cm-empty">이 과목은 남은 과제나 시험이 없어요.</div>')
        for e in left_tasks:
            d = dparse(e["date"])
            n = (d - t).days
            a, b = st.columns([5, 1.6], vertical_alignment="center")
            a.markdown(f'<div class="cm-row" style="border:0"><div class="bar" style="background:{fg}"></div><div>'
                       f'<div class="b">{ICON.get(e["category"], "")} {esc(e["title"])} '
                       f'<span class="cm-dday {"hot" if n <= 1 else ""}">{dday(d)}</span></div>'
                       f'<div class="s">{fmt_date(d)} {esc(tlabel(e))} · {esc(e["status"])}</div></div></div>',
                       unsafe_allow_html=True)
            if b.button("같이 하기" if e["status"] == "시작 전" else "이어서", key=f"cs_{e['id']}", width="stretch"):
                start_study(e)
                st.rerun()
        st.write("")
        H(f'<div class="cm-h2">용어 <em>{len(terms)}</em></div>')
        if terms:
            chips = ""
            for n in terms[:16]:
                tr = f'<em>{esc(n["tr"])}</em>' if n["tr"] else ""
                chips += f'<span>{esc(n["ko"])}{tr}</span>'
            H(f'<div class="cm-kw">{chips}</div>')
            st.button("용어 노트에서 보기", key="c_terms", on_click=go, args=("용어 노트",), type="tertiary")
        else:
            H('<div class="cm-empty">AI 메이트에게 이 과목 용어를 물어보면 여기에 모여요.</div>')
    with right:
        a, b = st.columns([3, 1.6], vertical_alignment="center")
        a.markdown(f'<div class="cm-h2">노트 <em>{len(mats)}</em></div>', unsafe_allow_html=True)
        b.button("노트 만들기", key="c_new", icon=":material/add:", on_click=go, args=("새로 만들기",),
                 kwargs={"hub": "녹음"}, width="stretch")
        if mats:
            note_list(mats, "cn")
        else:
            H('<div class="cm-empty">이 과목 강의를 녹음하거나 자료를 올리면 노트가 생겨요.</div>')


def page_library():
    ss = st.session_state
    mats = ss.materials
    H(f'<h1 class="cm-h1">노트</h1><p class="cm-lead">강의 녹음, 강의자료, 필기가 과목별로 모여요. '
      'AI 메이트가 과제와 시험을 도울 때 이 노트를 먼저 참고해요.</p>')
    a, b, c = st.columns([3.2, 2, 1.4], vertical_alignment="bottom")
    q = a.text_input("찾기", placeholder="제목, 내용, 스크립트로 찾기", key="lib_q", icon=":material/search:",
                     label_visibility="collapsed")
    kind = b.segmented_control("종류", ["전체", "녹음", "자료", "글"], default="전체", key="lib_kind",
                               label_visibility="collapsed") or "전체"
    c.button("새 노트", icon=":material/add:", type="primary", on_click=go, args=("새로 만들기",),
             kwargs={"hub": "녹음"}, width="stretch")
    groups = []
    for m in mats:
        g = m["course"] or "과목 미지정"
        if g not in groups:
            groups.append(g)
    for n in courses():
        if n not in groups:
            groups.append(n)
    if ss.get("lib_course") not in ["전체"] + groups:
        ss.lib_course = "전체"
    pick = st.pills("과목", ["전체"] + groups, key="lib_course", label_visibility="collapsed") or "전체"
    rows = [m for m in mats
            if (pick == "전체" or (m["course"] or "과목 미지정") == pick)
            and (kind == "전체" or mkind(m) == kind)
            and (not q.strip() or q.strip().lower() in (m["title"] + m.get("summary", "") + note_text(m)).lower())]
    st.write("")
    if not mats:
        cheer("아직 저장한 노트가 없어요", "홈에서 강의 녹음이나 자료를 올리거나, AI 메이트 대화에 자료를 첨부해도 여기에 모여요.")
        return
    if not rows:
        H('<div class="cm-empty">조건에 맞는 노트가 없어요.</div>')
        return
    note_list(rows, "ln")


def del_material_go(mid):
    del_material(mid)
    go("노트")


def ask_note(mid):
    ss = st.session_state
    m = get_material(mid)
    q = str(ss.get(f"nq_{mid}") or "").strip()
    if not m or not q:
        return
    m.setdefault("chat", []).append({"q": q, "a": note_answer(m, q)})
    m["chat"] = m["chat"][-12:]
    ss[f"nq_{mid}"] = ""


def page_note():
    ss = st.session_state
    m = get_material(ss.get("note_id") or "")
    if not m:
        go("노트")
        st.rerun()
    kind = mkind(m)
    icon, _ = KINDS[kind]
    terms = note_terms(m)
    H(f'<div class="cm-crumb">노트 <span>›</span> <b>{esc(m["course"] or "과목 미지정")}</b></div>'
      f'<h1 class="cm-h1">{esc(m["title"])}</h1>')
    meta = [f'<span class="cm-chip">{icon} {kind}</span>', cchip(m["course"]) if m.get("course") else "",
            f'<span>{esc(m["at"])}</span>']
    if m.get("length"):
        meta.append(f'<span>길이 {esc(m["length"])}</span>')
    if m.get("source"):
        meta.append(f'<span>{esc(m["source"])}</span>')
    H('<div class="cm-meta">' + " ".join(x for x in meta if x) + "</div>")
    if ss.pop("demo_note", False):
        st.info("AI 키가 없어서 예시 강의 녹음으로 만든 노트예요. 키를 연결하면 올린 녹음을 실제로 받아 적어요.")

    a, b, c, d, _ = st.columns([1.8, 1.3, 1, 1, 2.6], vertical_alignment="center")
    if a.button("이 노트로 공부하기", type="primary", key="n_study", width="stretch", icon=":material/school:"):
        if ai_ready():
            study_material(m["id"])
        else:
            ss.note_tab = "퀴즈"
            go("노트보기")
        st.rerun()
    b.download_button("내보내기", data=note_export(m).encode("utf-8"), file_name=f'{m["title"]}.txt',
                      mime="text/plain", width="stretch", icon=":material/download:")
    with c.popover("수정", width="stretch"):
        with st.form(f"ne_{m['id']}"):
            title = st.text_input("노트 이름", value=m["title"])
            opts = ["미지정"] + courses()
            co = st.selectbox("과목", opts, index=opts.index(m["course"]) if m["course"] in opts else 0)
            if st.form_submit_button("저장", type="primary"):
                m["title"] = title.strip() or m["title"]
                m["course"] = "" if co == "미지정" else co
                st.rerun()
    d.button("삭제", key="n_del", on_click=del_material_go, args=(m["id"],), width="stretch")
    st.write("")

    left, right = st.columns([7, 5], gap="large")
    words = [ko for ko, _, _ in terms]
    with left:
        if m.get("transcript"):
            H(f'<div class="cm-h2">스크립트 <em>{len(m["transcript"])}개 구간</em></div>')
            H('<div class="cm-script">' + "".join(
                f'<div class="cm-seg"><div class="ts">{esc(t)}</div><div class="tx">{highlight(x, words)}</div></div>'
                for t, x in m["transcript"]) + "</div>")
            H('<p class="cm-note" style="margin-top:8px">형광펜은 이 강의에서 나온 전공 용어예요.</p>')
        elif m.get("body"):
            H('<div class="cm-h2">원문</div>')
            H(f'<div class="cm-body">{highlight(m["body"], words)}</div>')
        else:
            H('<div class="cm-h2">원문</div>')
            H('<div class="cm-cheer"><div><b>원본 파일은 보관하지 않아요</b>'
              '<span>올린 자료에서 뽑은 요약과 핵심, 용어만 저장돼요. 오른쪽에서 확인하세요.</span></div></div>')
        st.write("")
        H('<div class="cm-h2">내 메모</div>')
        memo = st.text_area("내 메모", value=m.get("memo", ""), key=f"memo_n_{m['id']}", height=120,
                            label_visibility="collapsed", placeholder="수업에서 따로 적어 둘 내용을 남겨 두세요.")
        if memo != m.get("memo", ""):
            m["memo"] = memo

    with right:
        with st.container(key="ai_panel"):
            tabs = ["AI 요약", "키워드", "AI 질문", "퀴즈"]
            tkey = f"ntab_{m['id']}"
            want = ss.pop("note_tab", "")
            if want in tabs:
                ss[tkey] = want
            elif ss.get(tkey) not in tabs:
                ss[tkey] = "AI 요약"
            tab = st.segmented_control("AI 패널", tabs, key=tkey, label_visibility="collapsed") or "AI 요약"
            if tab == "AI 요약":
                H(f'<div class="cm-sum">{esc(m.get("summary", ""))}</div>')
                if m.get("points"):
                    H('<div class="cm-h2" style="margin-top:6px">핵심</div><ul class="cm-pts">'
                      + "".join(f"<li>{esc(x)}</li>" for x in m["points"]) + "</ul>")
            elif tab == "키워드":
                if not terms:
                    H('<div class="cm-empty">이 노트에서 뽑은 용어가 없어요.</div>')
                else:
                    H('<div class="cm-kw">' + "".join(
                        f'<span>{esc(ko)}{f"<em>{esc(tr)}</em>" if tr else ""}</span>' for ko, tr, _ in terms) + "</div>")
                    H("".join(f'<div class="cm-qa"><div class="q">{esc(ko)}</div><div class="a">{esc(dsc)}</div></div>'
                              for ko, _, dsc in terms if dsc))
                    H('<p class="cm-note" style="margin-top:10px">이 용어들은 용어 노트에도 저장돼 있어요.</p>')
            elif tab == "AI 질문":
                H('<p class="cm-note" style="margin:0 0 8px">이 노트 내용만 근거로 답해요.</p>')
                for x in m.get("chat") or []:
                    H(f'<div class="cm-qa"><div class="q">{esc(x["q"])}</div>'
                      f'<div class="a">{fix_md(x["a"]).replace(chr(10), "<br>")}</div></div>')
                if not m.get("chat"):
                    sug = [f"{terms[0][0]}이 뭐야?" if terms else "핵심만 세 줄로 정리해 줘", "시험에 나올 만한 부분은?"]
                    for i, s in enumerate(sug):
                        if st.button(s, key=f"nsug_{i}", type="tertiary"):
                            m.setdefault("chat", []).append({"q": s, "a": note_answer(m, s)})
                            st.rerun()
                st.text_input("질문", key=f"nq_{m['id']}", placeholder="이 강의에서 궁금한 걸 물어보세요",
                              on_change=ask_note, args=(m["id"],), label_visibility="collapsed")
            else:
                if ai_ready():
                    if st.button("AI로 예상 문제 만들기" if not m.get("quiz") else "새 문제 만들기", key="nquiz",
                                 type="primary", width="stretch"):
                        with st.spinner("문제를 만들고 있어요"):
                            qs, err = note_quiz(m)
                        if err:
                            st.warning(err)
                        else:
                            m["quiz"] = qs
                    for i, x in enumerate(m.get("quiz") or []):
                        with st.expander(f"{i + 1}. {x['q']}"):
                            st.markdown(x["a"] + (f"  \n근거: [{x['t']}]" if x.get("t") else ""))
                pool = [(ko, dsc) for ko, _, dsc in terms if dsc]
                if len(pool) >= 2:
                    H('<div class="cm-h2" style="margin-top:12px">용어 퀴즈</div>')
                    rnd = random.Random(m["id"])
                    distract = [g["t"]["ko"] for v in GLOSSARY.values() for g in v]
                    with st.form(f"nqz_{m['id']}"):
                        picks = []
                        for i, (ko, dsc) in enumerate(pool[:4]):
                            others = [x for x in dict.fromkeys([k for k, _ in pool] + distract) if x != ko]
                            rnd.shuffle(others)
                            opts = others[:3] + [ko]
                            rnd.shuffle(opts)
                            picks.append(st.radio(f"{i + 1}. {dsc}", opts, index=None, key=f"nqr_{m['id']}_{i}"))
                        sub = st.form_submit_button("채점하기", type="primary")
                    if sub:
                        score = sum(1 for p_, (ko, _) in zip(picks, pool) if p_ == ko)
                        (st.success if score == len(picks) else st.info)(f"{len(picks)}문제 중 {score}문제 맞혔어요.")
                elif not ai_ready():
                    H('<div class="cm-empty">용어가 두 개 이상 있어야 퀴즈를 만들 수 있어요.</div>')


# ─────────────────────────────────────────────────────────────
# 화면: 함께 학습
# ─────────────────────────────────────────────────────────────
def draft_feedback(text, terms):
    body = text.strip()
    chars = len(re.sub(r"\s", "", body))
    paras = [p for p in re.split(r"\n\s*\n|\n", body) if p.strip()]
    sents = [s for s in re.split(r"(?<=[.!?。다요])\s+", body) if s.strip()]
    avg = (sum(len(s) for s in sents) / len(sents)) if sents else 0
    used = [t for t in terms if t in body]
    cited = bool(re.search(r"\(\d{4}\)|\d{4}\)|출처|참고문헌|https?://", body))
    res = [(chars >= 300, f"분량: 공백 제외 {chars}자" + ("" if chars >= 300 else ". 아직 짧아요. 주장마다 근거 문장을 하나씩 더해 보세요.")),
           (len(paras) >= 3, f"구성: {len(paras)}문단" + ("" if len(paras) >= 3 else ". 서론, 본론, 결론이 나뉘도록 문단을 나눠 보세요.")),
           (0 < avg <= 70, f"문장 길이: 평균 {avg:.0f}자" + ("" if 0 < avg <= 70 else ". 긴 문장은 두 개로 나누면 읽기 쉬워요.")),
           (bool(used), ("수업 용어 사용: " + ", ".join(used)) if used else "수업 용어: 수업에서 배운 개념어가 보이지 않아요. 용어 탭의 개념을 연결해 보세요."),
           (cited, "출처 표기: 있어요" if cited else "출처 표기: 찾지 못했어요. 인용한 자료의 저자와 연도를 적어 주세요.")]
    return res


def page_study():
    ss = st.session_state
    todo = [e for e in todo_items() if e["status"] != "완료"]
    H('<h1 class="cm-h1">같이 하면 <mark>시작이 쉬워요</mark></h1>')
    if not todo:
        st.info("진행할 과제나 시험이 없어요. ‘대화’ 화면에서 일정을 먼저 등록해 주세요.")
        return
    ids = [e["id"] for e in todo]
    idx = ids.index(ss.study_id) if ss.study_id in ids else 0
    pick = st.selectbox("무엇을 할까요?", ids, index=idx,
                        format_func=lambda i: f"{label(get_event(i))} ({dday(dparse(get_event(i)['date']))})")
    ss.study_id = pick
    e = get_event(pick)
    d = dparse(e["date"])
    k = lang_key()
    terms = GLOSSARY.get(e["course"], [])
    all_terms = terms or [g for v in GLOSSARY.values() for g in v]
    H(f'<p class="cm-lead">{chip(e["category"])} &nbsp;<b>{esc(label(e))}</b> · '
      f'{fmt_date(d)} {esc(e["time"])} 마감 · <span class="cm-dday">{dday(d)}</span></p>')
    H('<span class="cm-demo">데모 안내</span> <span class="cm-note">이 화면의 분석과 제안은 미리 준비한 규칙과 예시 자료로 만들어져요. '
      '실제 서비스에서는 AI가 올린 자료를 읽고 답합니다.</span>')
    st.write("")
    t1, t2, t3, t4, t5, t6 = st.tabs(["요구사항", "아이디어", "학습 계획", "용어·번역", "초안 피드백", "예상 문제"])

    with t1:
        rows = [("과목", e["course"] or "미지정"), ("마감", f"{fmt_date(d)} {e['time']}")]
        for line in (e["details"] or "").split("\n"):
            if ":" in line:
                a, b = line.split(":", 1)
                rows.append((a.strip(), b.strip()))
        H('<div class="cm-cand" style="border-width:1px;border-color:var(--line)"><dl>'
          + "".join(f"<dt>{esc(a)}</dt><dd>{esc(b)}</dd>" for a, b in rows) + "</dl></div>")
        have = {a for a, _ in rows}
        need = [x for x in (["제출", "분량", "주제"] if e["category"] == "과제" else ["범위", "방식"]) if x not in have]
        if need:
            st.warning("아직 확인되지 않은 항목: " + ", ".join(need) + ". 공지를 다시 보거나 교수님께 확인해 두면 좋아요.")
        else:
            st.success("제출에 필요한 정보가 모두 정리돼 있어요.")

    with t2:
        H('<div class="cm-h2">이런 방향은 어때요?</div>')
        for i, idea in enumerate(IDEAS.get(e["course"], GENERIC_IDEAS)):
            st.checkbox(idea, key=f"idea_{e['id']}_{i}")
        st.text_area("떠오르는 생각을 적어 두세요", key=f"memo_{e['id']}", height=100,
                     placeholder="예: 편의점 사례로 하고 싶은데 자료가 충분할지 모르겠음")

    with t3:
        steps = PLAN_STEPS.get(e["category"], PLAN_STEPS["과제"])
        span = max((d - today()).days, 0)
        done = ss.plan_done.setdefault(e["id"], [False] * len(steps))
        H(f'<div class="cm-h2">마감까지 {span}일, {len(steps)}단계로 나눴어요</div>')
        for i, s in enumerate(steps):
            when = today() + timedelta(days=round(i * span / (len(steps) - 1)))
            done[i] = st.checkbox(f"{fmt_date(when)} · {s}", value=done[i], key=f"plan_{e['id']}_{i}")
        st.progress(sum(done) / len(steps), text=f"{sum(done)}/{len(steps)} 단계 완료")

    with t4:
        q = st.text_input("용어 찾기", placeholder="예: 갈등, channel, 尺度")
        shown = [g for g in all_terms if not q.strip() or any(q.strip().lower() in v.lower() for v in g["t"].values())]
        if not shown:
            H('<div class="cm-empty">용어집에 없는 말이에요. 다른 단어로 찾아보세요.</div>')
        for g in shown:
            other = g["t"]["en"] if k == "ko" else g["t"][k]
            body = g["d"][k]
            sub = f'<p style="color:var(--mute)">{esc(g["d"]["ko"])}</p>' if k != "ko" else ""
            H(f'<div class="cm-term"><span class="b">{esc(g["t"]["ko"])}</span><span class="o">{esc(other)}</span>'
              f'<p>{esc(body)}</p>{sub}</div>')
        H('<div class="cm-h2" style="margin-top:18px">강의자료에서 용어 찾아 풀이하기</div>')
        src = st.text_area("강의자료 문장을 붙여 넣어 보세요", height=110, key=f"src_{e['id']}",
                           placeholder="예: 제조업체가 직영 온라인몰을 열면 기존 대리점과 경로 갈등이 발생할 수 있다.")
        if src.strip():
            found = [g for g in [x for v in GLOSSARY.values() for x in v]
                     if any(v.lower() in src.lower() for v in (g["t"]["ko"], g["t"]["en"], g["t"]["ja"], g["t"]["zh"]))]
            if found:
                for g in found:
                    st.markdown(f"**{g['t']['ko']}** ({g['t']['en'] if k == 'ko' else g['t'][k]}): {g['d'][k]}")
            else:
                st.caption("이 문장에서는 용어집에 있는 전공 용어를 찾지 못했어요.")
            st.caption("데모에서는 용어 단위 풀이만 제공해요. 문장 전체 번역은 실제 서비스에서 지원할 예정이에요.")

    with t5:
        draft = st.text_area("초안을 붙여 넣으면 기본 점검을 해 드려요", height=220, key=f"draft_{e['id']}")
        if draft.strip():
            for ok, msg in draft_feedback(draft, [g["t"]["ko"] for g in all_terms]):
                (st.success if ok else st.warning)(msg)
        else:
            H('<p class="cm-note">분량, 문단 구성, 문장 길이, 수업 용어 사용, 출처 표기를 확인해요.</p>')

    with t6:
        rnd = random.Random(e["id"])
        qs = all_terms[:]
        rnd.shuffle(qs)
        qs = qs[:4]
        with st.form(f"quiz_{e['id']}"):
            answers = []
            for i, g in enumerate(qs):
                others = [x["t"]["ko"] for x in all_terms if x is not g]
                rnd.shuffle(others)
                opts = others[:3] + [g["t"]["ko"]]
                rnd.shuffle(opts)
                answers.append(st.radio(f"{i + 1}. {g['d'][k]}", opts, index=None, key=f"q_{e['id']}_{i}"))
            sub = st.form_submit_button("채점하기", type="primary")
        if sub:
            score = sum(1 for a, g in zip(answers, qs) if a == g["t"]["ko"])
            (st.success if score == len(qs) else st.info)(f"{len(qs)}문제 중 {score}문제 맞혔어요.")
            for a, g in zip(answers, qs):
                if a != g["t"]["ko"]:
                    st.caption(f"정답: {g['t']['ko']} · {g['d']['ko']}")


# ─────────────────────────────────────────────────────────────
# 화면: 설정
# ─────────────────────────────────────────────────────────────
def page_settings():
    ss = st.session_state
    p = ss.profile
    H('<h1 class="cm-h1">설정</h1>')
    a, b = st.columns(2, gap="large")
    with a:
        H('<div class="cm-h2">내 정보</div>')
        with st.form("prof"):
            name = st.text_input("이름 또는 닉네임", value=p["name"])
            school = st.selectbox("학교", SCHOOLS, index=SCHOOLS.index(p["school"]) if p["school"] in SCHOOLS else 0)
            major = st.text_input("전공·학과", value=p["major"])
            langs = list(LANGS.keys())
            lang = st.selectbox("용어 해설 언어", langs, index=langs.index(p["lang"]) if p["lang"] in langs else 0)
            if st.form_submit_button("저장", type="primary"):
                p.update(name=name.strip() or p["name"], school=school, major=major.strip(), lang=lang)
                st.toast("내 정보를 저장했어요.")
    with b:
        H('<div class="cm-h2">마감 알림 시점</div>')
        for n in (3, 2, 1, 0):
            ss.stages[n] = st.toggle(f"{STAGES[n][0]} · {STAGES[n][1]}", value=ss.stages.get(n, True), key=f"stg_{n}")
        st.write("")
        H('<div class="cm-h2">외부 캘린더</div>')
        st.download_button("캘린더 파일(.ics) 내려받기", data=ics_text().encode("utf-8"),
                           file_name="mate.ics", mime="text/calendar")
        st.write("")
        H('<div class="cm-h2">요금제</div>')
        H(f'<p class="cm-note">지금: {"mate " + ss.get("plus") if ss.get("plus") else "Free (AI 대화 하루 " + str(FREE_AI) + "번)"}</p>')
        st.button("요금제 보기", key="to_price", icon=":material/workspace_premium:", on_click=go, args=("요금제",))
        st.write("")
        H('<div class="cm-h2">데모 초기화</div>')
        st.button("처음부터 다시 시작", on_click=reset_all)
        if auth_on():
            st.write("")
            H('<div class="cm-h2">계정</div>')
            if logged_in():
                H(f'<p class="cm-note">{esc(user_email())} · '
                  + ("자동 저장 켜짐" if ss.get("store_ok") else "저장 안 됨") + '</p>')
                st.button("로그아웃", key="logout", icon=":material/logout:", on_click=st.logout)
            else:
                H('<p class="cm-note">둘러보기 중이라 창을 닫으면 내용이 사라져요.</p>')
                st.button("로그인하기", key="to_login", icon=":material/login:", on_click=leave_guest)
    st.divider()
    H('<p class="cm-note">' + ai_status() + '사진 인식: ' + ('AI 연결됨. 시간표와 공지 캡처를 실제로 읽어요.' if ai_ready() else 'AI 키 없음. 예시 데이터로 동작해요.')
      + ' ' + ('대화도 AI가 이해하고 답해요.' if ai_ready() else '대화 이해는 규칙 기반이에요.') + ' 학사일정은 예시 데이터입니다. '
      + ('로그인 중이라 내용이 자동 저장돼요.' if logged_in() and st.session_state.get('store_ok') else '지금은 저장되지 않아서 창을 닫으면 내용이 사라져요.') + '</p>')


# ─────────────────────────────────────────────────────────────
# 실행
# ─────────────────────────────────────────────────────────────
PAGES = {"홈": page_home, "대화": page_chat, "오늘 할 일": page_today, "캘린더": page_calendar,
         "과제·시험": page_tasks, "시간표": page_timetable, "노트": page_library, "노트보기": page_note,
         "새로 만들기": page_new, "용어 노트": page_notes, "함께 학습": page_study, "과목": page_course,
         "설정": page_settings, "요금제": page_pricing}

# 상단 메뉴: 메뉴 이름 → [(화면 키, 이름, 아이콘, 한 줄 설명)]
TOOLS = {
    "일정 도구": [("오늘 할 일", "오늘 할 일", "🔔", "마감 알림과 오늘·내일 일정"),
              ("캘린더", "캘린더", "📅", "월간·주간 보기, 구글·애플 캘린더로 내보내기"),
              ("과제·시험", "과제·시험", "✅", "시작 전, 진행 중, 완료로 나눈 보드"),
              ("시간표", "시간표", "🗓️", "이번 학기 주간 시간표")],
    "학습 도구": [("대화", "AI 메이트", "💬", "일정 등록부터 과제 풀이까지 대화로"),
              ("용어 노트", "용어 노트", "🔖", "물어본 전공 용어를 과목별로 모아 복습"),
              ("함께 학습", "함께 학습", "📚", "요구사항, 학습 계획, 초안 점검, 예상 문제")],
}
MENUS = ["일정 도구", "학습 도구", "과목별", "노트"]


def page_group(page):
    for g, items in TOOLS.items():
        if page in [k for k, *_ in items]:
            return g
    if page == "과목":
        return "과목별"
    if page in ("노트", "노트보기", "새로 만들기"):
        return "노트"
    return ""


def tool_items(g):
    return [x for x in TOOLS[g] if not (x[0] == "함께 학습" and ai_ready())]


def toggle_menu(name):
    ss = st.session_state
    ss.menu = "" if ss.get("menu") == name else name


def open_course(c):
    go("과목", course_sel=c)


def open_new(kind=""):
    go("새로 만들기", hub=kind)


def topbar():
    ss = st.session_state
    here = page_group(ss.page)
    with st.container(key="topbar"):
        cols = st.columns([1.25, 1.15, 1.15, 1.05, .9, 1.3, 1, 1.15, 1.35, .7], vertical_alignment="center", gap="small")
        cols[0].button("mate", key="top_logo", on_click=go, args=("홈",), type="tertiary")
        for col, name in zip(cols[1:5], MENUS):
            col.button(name, key=f"top_{MENUS.index(name)}", on_click=toggle_menu, args=(name,),
                       type="primary" if ss.get("menu") == name or (here == name and not ss.get("menu")) else "tertiary")
        cols[6].button("요금제", key="top_price", icon=":material/workspace_premium:", on_click=go, args=("요금제",),
                       type="primary" if ss.page == "요금제" else "tertiary", width="stretch")
        cols[7].button("AI 메이트", key="top_ai", icon=":material/forum:", on_click=go, args=("대화",),
                       type="secondary", width="stretch")
        cols[8].button("새로 만들기", key="top_new", icon=":material/add:", on_click=open_new, width="stretch")
        cols[9].button(esc((ss.profile.get("name") or "나")[:3]), key="top_me", on_click=go, args=("설정",),
                       type="tertiary", help="설정")
    if ss.get("menu"):
        menu_panel(ss.menu)


def menu_item(col, key, icon, bg, title, desc, on_click, args=(), kwargs=None):
    with col.container(key=f"mi_{key}"):
        a, b = st.columns([1, 5.2], vertical_alignment="center", gap="small")
        a.markdown(f'<div class="cm-mic" style="background:{bg}">{icon}</div>', unsafe_allow_html=True)
        with b:
            st.button(title, key=f"mb_{key}", on_click=on_click, args=args, kwargs=kwargs, type="tertiary")
            H(f'<div class="cm-mdesc">{esc(desc)}</div>')


def menu_panel(name):
    ss = st.session_state
    with st.container(key=f"menu_panel_{MENUS.index(name)}"):
        col = st.container()
        if name in TOOLS:
            for i, (k, title, icon, desc) in enumerate(tool_items(name)):
                menu_item(col, f"{MENUS.index(name)}_{i}", icon, "#EEF2FF", title, desc, go, (k,))
        elif name == "과목별":
            names = courses()
            col.markdown(f'<div class="cm-msec first">이번 학기 {len(names)}과목</div>', unsafe_allow_html=True)
            if not names:
                col.markdown('<div class="cm-empty" style="padding:8px 12px">등록된 과목이 없어요.</div>', unsafe_allow_html=True)
            for i, c in enumerate(names):
                bg, fg = course_color(c)
                n_task = len([e for e in todo_items() if e["course"] == c and e["status"] != "완료"])
                n_note = len(materials_for(c))
                when, _ = course_meta(c)
                desc = f"남은 과제 {n_task} · 노트 {n_note}" + (f" · {when.split(',')[0]}" if when else "")
                menu_item(col, f"c_{i}", '<i style="background:%s"></i>' % fg, bg, c, desc, open_course, (c,))
        else:
            menu_item(col, "n_all", "🗂️", "#EEF2FF", "전체 노트", f"녹음·자료·필기 {len(ss.materials)}개를 과목별로", go, ("노트",))
            menu_item(col, "n_rec", "🎙️", "#FFF4D6", "강의 녹음으로 만들기", "스크립트, 요약, 전공 용어를 자동으로", open_new, ("녹음",))
            menu_item(col, "n_doc", "📄", "#EEF0FF", "자료·필기로 만들기", "PDF, 슬라이드 캡처, 붙여 넣은 필기", open_new, ("자료",))
            if ss.materials:
                col.markdown('<div class="cm-msec">최근 노트</div>', unsafe_allow_html=True)
            for m in ss.materials[:3]:
                icon, bg = KINDS[mkind(m)]
                menu_item(col, f"n_{m['id']}", icon, bg, m["title"],
                          f'{m.get("course") or "과목 미지정"} · {m["at"][5:].replace("-", ".")}', open_note, (m["id"],))


def subnav():
    """일정 도구·학습 도구 화면 위에 같은 묶음의 다른 화면으로 가는 탭을 둔다."""
    ss = st.session_state
    g = page_group(ss.page)
    if g not in TOOLS:
        return
    items = tool_items(g)
    with st.container(key="subnav"):
        cols = st.columns([1] * len(items) + [max(1, 7 - len(items))], gap="small")
        for col, (k, title, icon, _) in zip(cols, items):
            text = title + (f" {len(alerts())}" if k == "오늘 할 일" and alerts() else "")
            col.button(text, key=f"sub_{k}", on_click=go, args=(k,),
                       type="primary" if ss.page == k else "tertiary", width="stretch")


def render():
    ss = st.session_state
    H('<style>[data-testid="stSidebar"],[data-testid="stSidebarCollapsedControl"],'
      '[data-testid="stExpandSidebarButton"]{display:none;}</style>')
    if auth_on() and not logged_in() and not ss.get("guest"):
        page_login()
        return
    if logged_in():
        load_user()
    if not ss.onboarded:
        page_onboarding()
        return
    strip_samples()
    fix_classes()
    if ss.page == "함께 학습" and ai_ready():
        ss.page = "대화"
    topbar()
    if ss.pop("show_paywall", False):
        paywall()
    if ss.get("store_msg"):
        st.warning(ss.store_msg)
    if ss.get("praise"):
        st.toast(f"수고했어요! ‘{ss.praise}’ 끝!", icon="🎓")
        ss.praise = ""
    subnav()
    PAGES.get(ss.page, page_home)()


def main():
    init()
    render()
    save_user()


main()
