import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from convert import convert, eng_type_to_kor, kor_type_to_eng
from words import AMBIGUOUS_WORDS, ENGLISH_WORDS


class ConvertTest(unittest.TestCase):
    def test_convert(self):
        cases = {
            "": "",
            "dkssud": "안녕",
            "ㅗ디ㅣㅐ": "hello",
            "rkqtdl djqtek": "값이 없다",
            "dkssud 안녕": "안녕 안녕",
            # 숫자, 공백, 기호로 시작
            "123 dkssud": "123 안녕",
            ' "dkssud"': ' "안녕"',
            "1. ㅗ디ㅣㅐ": "1. hello",
            "123 !?": "123 !?",
            # 대문자
            "Dkssud": "안녕",
            "ERTQWOP": "ㄸㄲㅆㅃ쨰ㅖ",
            # 모음 연타
            "kho": "ㅏㅙ",
            "dkk": "아ㅏ",
            "dkkr": "아ㅏㄱ",
        }
        for src, expected in cases.items():
            with self.subTest(src=src):
                self.assertEqual(convert(src), expected)

    def test_converts_only_mistyped_words(self):
        cases = {
            "dkssud API": "안녕 API",
            "API dkssud": "API 안녕",
            "1. API ㅗ디ㅣㅐ": "1. API hello",
            "gksrmf hello": "한글 hello",
            "ㅗ디ㅣㅐ 안녕": "hello 안녕",
            "API를 ghcnf": "API를 호출",
            "DB 서버 wjqthr": "DB 서버 접속",
            "the dkssud": "the 안녕",
            "https://a.com dkssud": "https://a.com 안녕",
            "me@test.com dusfkr": "me@test.com 연락",
            "https://a.com": "https://a.com",
            # 앞뒤 단어에 따라 달라지는 단어
            "ㅑ ㅈ뭇 새 애 ㅑㅅ": "i want to do it",
            "I want to go": "ㅑ ㅈ뭇 새 해",
            "so rkqkd": "내 가방",
            "새 가방 ㅗ디ㅣㅐ": "새 가방 hello",
            # 일부러 쓴 낱자모와 글머리 기호
            "dkssud zzz": "안녕 ㅋㅋㅋ",
            "dkssudzz qksrkqtmqslek": "안녕ㅋㅋ 반갑습니다",
            "안녕ㅋㅋ ㅗ디ㅣㅐ": "안녕ㅋㅋ hello",
            "ㅇ 회의 sodyd": "ㅇ 회의 내용",
            "감사해요ㅠ ㅗ디ㅣㅐ": "감사해요ㅠ hello",
            "오늘 회의 ㅇㅋㅇㅋ sodyd": "오늘 회의 ㅇㅋㅇㅋ 내용",
            "ㄹㅇㅋㅋ dkssud": "ㄹㅇㅋㅋ 안녕",
            # 한글로도 조합되는 흔한 영단어
            "dkssud and hello": "안녕 and hello",
            "check gownj": "check 해줘",
            "end date ghkrdls": "end date 확인",
            "서버 run gownj": "서버 run 해줘",
            "C# class wkrtjd": "C# class 작성",
            "command dlqfur": "command 입력",
            "ㅗ디ㅣㅐ 뭉 소무ㅏ ㅛㅐㅕ": "hello and thank you",
            "촏차 솓 랴ㅣㄷ": "check the file",
            "햣 커밋": "git 커밋",
            # 약어는 앞뒤 단어 판단에 영향을 주지 않음
            "PR go wnj": "PR 해 줘",
            "cjt god tkrwp": "첫 행 삭제",
            "Rna API": "꿈 API",
            "slack 확인 gownj": "slack 확인 해줘",
            "env 파일 ghkrdls": "env 파일 확인",
            "걍 gownj": "걍 해줘",
            "서버 랙 wlsek": "서버 랙 진다",
            "ㅈ뭇 랙 ㅛㅐㅕ": "want for you",
            # 잘못 친 단어가 없으면 전체를 변환
            "안녕 하세요": "dkssud gktpdy",
            "hello world": "ㅗ디ㅣㅐ 재깅",
            # 공백과 줄바꿈 유지
            "dkssud\r\n\tgktpdy!": "안녕\r\n\t하세요!",
        }
        for src, expected in cases.items():
            with self.subTest(src=src):
                self.assertEqual(convert(src), expected)

    def test_word_lists_are_needed(self):
        for word in ENGLISH_WORDS | AMBIGUOUS_WORDS:
            with self.subTest(word=word):
                self.assertRegex(eng_type_to_kor(word), "^[가-힣]+[ㅋㅎㅠㅜ]*$")

    def test_all_syllables_round_trip(self):
        for code in range(0xAC00, 0xD7A4):
            ch = chr(code)
            self.assertEqual(eng_type_to_kor(kor_type_to_eng(ch)), ch)


if __name__ == "__main__":
    unittest.main()
