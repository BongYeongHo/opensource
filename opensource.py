import requests

def get_popular_opensource_projects(language="", limit=5):
    """
    GitHub API를 사용하여 별(Star)이 가장 많은 오픈소스 프로젝트를 가져옵니다.
    """
    # 검색 쿼리: star가 10,000개 이상인 저장소 검색
    query = "stars:>10000"
    if language:
        query += f" language:{language}"

    # GitHub Search API URL
    url = f"https://api.github.com/search/repositories?q={query}&sort=stars&order=desc"
    
    print(f"🔍 다음 URL에서 데이터를 가져옵니다: {url}\n")
    
    try:
        # API 요청 보내기
        response = requests.get(url)
        response.raise_for_status() # 오류 발생 시 예외 처리
        
        data = response.json()
        items = data.get("items", [])
        
        print(f"🌟 상위 {limit}개의 인기 오픈소스 프로젝트 🌟")
        print("-" * 40)
        
        for i, item in enumerate(items[:limit], 1):
            name = item.get("full_name")
            stars = item.get("stargazers_count")
            desc = item.get("description")
            repo_url = item.get("html_url")
            
            print(f"{i}. {name} (⭐ {stars:,})")
            print(f"   - 설명: {desc}")
            print(f"   - 링크: {repo_url}\n")
            
    except requests.exceptions.RequestException as e:
        print(f"데이터를 가져오는 중 오류가 발생했습니다: {e}")

# 실행 예시: 파이썬(Python)으로 작성된 가장 인기 있는 오픈소스 5개 검색
if __name__ == "__main__":
    get_popular_opensource_projects(language="python", limit=5)
    
# for test, add anything
