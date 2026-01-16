# 실행 파일 빌드 가이드

## Windows에서 빌드하기

1. `build.bat` 파일을 더블클릭하여 실행
   - 또는 명령 프롬프트에서 실행:
   ```cmd
   build.bat
   ```

2. 빌드가 완료되면 `dist` 폴더에 `ExperimentProtocolGenerator.exe` 파일이 생성됩니다.

3. 생성된 `.exe` 파일을 다른 PC로 복사하여 실행할 수 있습니다.

## Linux/Mac에서 빌드하기

1. 터미널에서 실행:
   ```bash
   chmod +x build.sh
   ./build.sh
   ```

2. 빌드가 완료되면 `dist` 폴더에 실행 파일이 생성됩니다.

## 수동 빌드

PyInstaller를 직접 사용하려면:

```bash
# 의존성 설치
pip install -r requirements.txt

# 실행 파일 생성
pyinstaller --onefile --windowed --name "ExperimentProtocolGenerator" test.py
```

## 빌드 옵션 설명

- `--onefile`: 단일 실행 파일로 생성 (모든 의존성 포함)
- `--windowed` (Windows) / `--noconsole` (Linux/Mac): 콘솔 창 숨김 (GUI 앱)
- `--name`: 생성될 실행 파일의 이름 지정

## 주의사항

- 첫 빌드는 시간이 걸릴 수 있습니다 (의존성 패키징)
- 생성된 실행 파일은 약 50-100MB 정도의 크기일 수 있습니다
- Windows Defender나 다른 안티바이러스가 실행 파일을 차단할 수 있습니다 (정상적인 동작)
