# M4A to MP3 Batch Converter

## 개요

이 프로그램은 파이썬과 Tkinter를 사용하여 대량의 M4A 오디오 파일을 MP3 포맷으로 빠르게 일괄 변환하는 도구입니다. 

멀티스레딩 기술을 통해 병렬 처리를 지원하며, 하위 폴더 탐색 및 실시간 진행 상황 모니터링 기능을 제공합니다. 별도의 복잡한 설치 없이 내장된 FFmpeg 라이브러리를 활용해 즉시 구동됩니다.

```
m4atomp3
├── 멀티스레드 병렬 처리
├── 하위 폴더 일괄 탐색
├── 실시간 모니터링
├── FFmpeg 자체 내장
└── 직관적인 UI
```

---

## 설치

### 요구 사항

| 항목 | 버전 |
|------|------|
| Python | 3.10 이상 |
| imageio-ffmpeg | 최신버전 |

### 의존성 설치

```bash
pip install imageio-ffmpeg
```
※ tkinter는 파이썬 설치 시 기본 내장되어 있으므로 별도로 설치하지 않으셔도 됩니다.

### 실행

```Bash
python m4amp3.py
```

```
입력 폴더: 변환할 .m4a 파일들이 있는 폴더를 지정합니다.

출력 폴더: 비워둘 경우 입력한 폴더 내부에 converted 폴더가 자동 생성되어 저장됩니다.

병렬 수: 컴퓨터 CPU 사양에 맞게 작업 개수(1~16)를 조절하여 최적화할 수 있습니다. (기본값: 4)
```

## 라이선스
본 소프트웨어는 **MIT License** 로 배포됩니다.

### 사용 라이브러리 라이선스
| 라이브러리 | 라이선스 | 고지 |
|-----------|---------|------|
|Python | PSF License | Copyright © Python Software Foundation
|Tkinter | PSF License | Included with Python Standard Library
|FFmpeg | GPL/LGPL | Copyright © FFmpeg Developers
|imageio-ffmpeg | BSD 2-Clause License | Copyright © imageio contributors
|imageio | BSD 2-Clause License | Copyright © imageio contributors
---
This software uses FFmpeg licensed under GPL/LGPL.
FFmpeg © FFmpeg Developers
https://ffmpeg.org/

## 연락처

- **이메일:** [lotus031315@gmail.com](mailto:lotus031315@gmail.com)
- **포트폴리오:** [https://joon041415.github.io/](https://joon041415.github.io/)

