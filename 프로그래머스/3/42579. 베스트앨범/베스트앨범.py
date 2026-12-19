from collections import defaultdict

"""
    1. 장르별로 카운팅해서 상위 두개 장르를 먼저 선정 (pop, classic)
    2. 해당 장르 노래들을 찾아서 고유번호랑 길이를 같이 저장
    3. 길이는 내림차순 고유번호는 오름차순으로 저장하고 앞에 두개 빼서 정답에 저장
"""
def solution(genres, plays):
    answer = []
    n = len(genres)
    
    # 각 장르별 시간을 기록
    genre_total = defaultdict(int)
    
    # 각 장르안에서 노래들의 시간과 고유번호를 리스트로 저장
    genre_list = defaultdict(list)
    
    for i in range(n):
        genre = genres[i]
        genre_total[genre] += plays[i]
        genre_list[genre].append((plays[i], i))
    
    # genre_total을 시간 순으로 정렬
    genre_total = sorted(genre_total.items(), key = lambda x: x[1], reverse = True)
    
    for genre, _ in genre_total:
        songs = genre_list[genre]
        songs.sort(key = lambda x: (-x[0], x[1]))
        
        for _, idx in songs[:2]:
            answer.append(idx)
        
    
    return answer






















