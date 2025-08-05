import re
txt = "The rain in Spain"
x = re.search("^The.*Spain$", txt)

if x:
    print("yes! we have a match")
else:
    print("no match")



regEx = '''
- 정규표현식 : 검색 패턴을 형성하는 문자 시퀀스이다
- 정규 표현식을 사용하면 문자열에 지정된 검색패턴이 포함되어 있는지 확인할 수 있다.
- import re
'''