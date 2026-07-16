# 4주차 — Django 프로젝트 구조와 MTV 실습

## 오늘의 목표
127.0.0.1:8000/greetings/hello/이름/ 접속 시
"안녕하세요, 이름님!"이 뜨는 mtv_practice 프로젝트 완성하기

## 시작 전 확인
- 가상환경이 켜져 있는지 확인 (.venv)
- 이 저장소를 클론한 폴더 안에서 시작

## 진행 순서
1. django-admin startproject mtv_practice .
2. python manage.py startapp greetings
3. INSTALLED_APPS에 greetings 등록
4. urls 연결 (project → app)
5. view + template 작성
6. python manage.py runserver로 확인

## 제출 규칙
- 본인 branch 생성 (예: feature/yoonjaewon-mtv)
- 완성 후 PR 생성
