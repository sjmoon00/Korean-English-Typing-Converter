# 한/영 타자 변환기 (Korean/English Typing Converter)

텍스트의 한글과 영문 타이핑을 상호 변환해주는 간단한 유틸리티입니다. 잘못된 키보드 레이아웃으로 입력한 텍스트를 올바른 형태로 변환합니다.

## 기능

- **영타 → 한글**: 영문으로 타이핑한 텍스트를 한글로 변환 (예: `dkssud` → `안녕`)
- **한글 → 영타**: 한글로 타이핑한 텍스트를 영문으로 변환 (예: `ㅗ디ㅣㅐ` → `hello`)
- **텍스트 자동 선택 변환**: 선택한 텍스트를 자동으로 인식, 변환하여 대체
- **잘못 친 단어만 변환**: 여러 단어를 선택하면 올바른 단어, 약어, URL, 이메일은 유지 (예: `dkssud API` → `안녕 API`)
- **가벼운 실행**: 상주하지 않고 필요할 때만 실행된 뒤 바로 종료

## 설치 방법

### 요구 사항

- Windows
- Python 3.11 이상
- [uv 패키지 관리자](https://docs.astral.sh/uv/)
- [PowerToys](https://learn.microsoft.com/ko-kr/windows/powertoys/install)

### 설치 단계

1. 이 저장소를 클론합니다:
```bash
git clone https://github.com/sjmoon00/Korean-English-Typing-Converter.git
```

2. 프로젝트 실행에 필요한 의존성과 가상환경을 설정합니다:
```bash
uv sync
```

3. 실행 파일로 변환합니다:
```bash
uv run pyinstaller -y --noconsole --onedir ./src/main.py
```
실행 파일은 `dist/main/main.exe`에 생성됩니다. 같은 폴더의 `_internal`이 있어야 실행되므로 exe만 따로 옮기지 마세요.

4. 실행 파일의 바로가기를 만들고 바탕화면 또는 `C:\Users\<YourUser>\AppData\Roaming\Microsoft\Windows\Start Menu\Programs` 폴더로 옮깁니다.

## 사용 방법

### 선택 텍스트 자동 변환 (main.py)

1. 변환하려는 텍스트를 선택합니다.
2. PowerToys Run으로 실행 파일을 실행합니다.
3. 선택한 텍스트가 자동으로 변환되어 원래 위치에 대체됩니다.

- 여러 단어를 선택하면 잘못 친 단어만 골라 변환합니다.
- 한 단어만 선택했거나 잘못 친 단어를 찾지 못하면 전체를 변환합니다. 판단이 틀렸다면 해당 단어만 선택해 다시 실행하세요.
- 선택한 텍스트가 없으면 아무것도 하지 않습니다. 단, 선택 없이 복사하면 현재 줄을 복사하는 편집기(VS Code 등)에서는 그 줄이 변환되어 삽입됩니다.
- 변환 후 기존 클립보드의 텍스트를 복원합니다. 이미지, 파일, 서식은 복원되지 않습니다.

### 단어가 잘못 변환될 때

`check`(촏차)처럼 영타로 해석해도 완성된 한글이 되는 영단어는 `src/words.py`의 목록으로 구분합니다. 목록에 없는 영단어가 한글로 바뀐다면 `ENGLISH_WORDS`에 추가하고 실행 파일을 다시 빌드하세요. 한글로도 자주 쓰이는 말이 되는 단어(`go` → 해)는 앞뒤 단어를 보고 판단하도록 `AMBIGUOUS_WORDS`에 추가합니다.

## 프로젝트 구조

| 파일 | 역할 |
|---|---|
| `src/main.py` | 선택 텍스트 복사, 변환, 붙여넣기, 클립보드 복원 |
| `src/convert.py` | 한/영 변환과 잘못 친 단어 판별 |
| `src/words.py` | 판별에 쓰는 영단어 목록 |
| `src/keyboard.py` | Win32 API를 이용한 키 입력과 포커스 확인 |
| `tests/` | 단위 테스트 |

## 테스트

```bash
uv run python -m unittest discover -s tests
```

## 단축키 설정 (권장)

원활한 사용을 위해 PowerToys를 통해 사용하기를 권장합니다.

### Windows
1. PowerToys Run을 활성화합니다.
2. 설치 단계에서 만든 바로가기의 이름을 검색합니다.
3. Enter를 누르면 실행됩니다.

### macOS / Linux
- 지원하지 않습니다. (Windows 클립보드와 키 입력 API를 사용합니다)

## 라이선스

MIT

## 기여하기

기여는 언제나 환영합니다! 이슈를 등록하거나 풀 리퀘스트를 보내주세요.

## 참고자료
- [한영타변환기 Alfred Workflow 개발기](https://pozafly.github.io/tools/alfred-korean-english-converter/)
- [한영타변환기 원본](https://theyt.net/wiki/%ED%95%9C%EC%98%81%ED%83%80%EB%B3%80%ED%99%98%EA%B8%B0)
