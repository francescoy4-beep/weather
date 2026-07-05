# 오늘 날씨 검색 웹앱

Open-Meteo API로 위치별 오늘 날씨를 불러오고, Matplotlib 그래프로 기온을 시각화하는 Flask 웹앱입니다.

## 로컬 실행 방법

### 1. 준비 사항

Python 3가 설치되어 있어야 합니다.

```bash
python3 --version
```

### 2. 필요한 패키지 설치

프로젝트 폴더에서 아래 명령어를 실행합니다.

```bash
python3 -m pip install -r requirements.txt
```

`requirements.txt`에는 다음 패키지가 포함되어 있습니다.

```text
Flask
matplotlib
```

### 3. 웹 서버 실행

아래 명령어로 Flask 서버를 실행합니다.

```bash
python3 app.py
```

정상적으로 실행되면 터미널에 다음과 비슷한 메시지가 표시됩니다.

```text
Running on http://127.0.0.1:5000
```

### 4. 웹 페이지 접속

브라우저에서 아래 주소로 접속합니다.

```text
http://127.0.0.1:5000
```

### 5. 사용 방법

1. 위치 입력창에 도시 이름을 입력합니다.
   예: `서울`, `부산`, `Seoul`, `New York`
2. `검색` 버튼을 누릅니다.
3. 오늘 시간별 기온 그래프와 날씨 표를 확인합니다.

### 6. 서버 종료

서버를 종료하려면 터미널에서 `Ctrl + C`를 누릅니다.

## Vercel 배포 방법

이 프로젝트는 Vercel Python Runtime에서 Flask 앱으로 배포할 수 있도록 구성되어 있습니다.

Vercel은 `app.py` 파일의 최상위 `app` 변수를 Flask 엔트리포인트로 사용합니다.

### 1. 배포 전 확인 파일

배포에 필요한 주요 파일은 다음과 같습니다.

```text
app.py
requirements.txt
.python-version
vercel.json
templates/index.html
public/styles.css
open_meteo_today.py
```

### 2. GitHub에 업로드 후 배포

1. 이 프로젝트를 GitHub 저장소에 업로드합니다.
2. Vercel 대시보드에서 `Add New Project`를 선택합니다.
3. GitHub 저장소를 선택합니다.
4. Framework Preset은 자동 감지 또는 `Other`로 둡니다.
5. 별도 Build Command는 입력하지 않아도 됩니다.
6. Deploy를 누릅니다.

### 3. Vercel CLI로 배포

Vercel CLI를 사용하는 경우 아래 명령어로 배포할 수 있습니다.

```bash
npm install -g vercel
vercel
```

프로덕션 배포는 아래 명령어를 사용합니다.

```bash
vercel --prod
```

### 4. 배포 후 사용

배포가 끝나면 Vercel이 제공하는 URL로 접속합니다.

```text
https://your-project-name.vercel.app
```

위치 입력창에 도시 이름을 넣고 검색하면, Open-Meteo API에서 오늘 날씨를 가져와 그래프와 표로 보여줍니다.

## 참고

- 날씨 데이터는 Open-Meteo API에서 가져옵니다.
- 위치 검색에는 Open-Meteo Geocoding API를 사용합니다.
- 인터넷 연결이 필요합니다.
- Vercel 배포 환경에서는 `.python-version`에 지정된 Python 3.12를 사용합니다.
