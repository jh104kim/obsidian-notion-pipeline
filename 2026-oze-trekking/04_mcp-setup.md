# MCP 연결 작업 목록

## 현재 상태

- Codex CLI에 Notion MCP를 등록했습니다.
- Notion MCP OAuth 로그인을 완료했습니다.
- `2026 오제트레킹` Notion 페이지 아래에 일정/준비물/확인 필요 DB와 자료 노트를 생성했습니다.
- 현재 대화 세션에 기존부터 노출된 `Notion legacy` 커넥터는 별도 인증 체계라 여전히 `UNAUTHORIZED`입니다.
- Notion DB 생성은 새로 등록된 Notion MCP가 로드되는 Codex 세션 또는 사용자의 Notion 화면에서 진행해야 합니다.
- Codex CLI에 Obsidian MCP를 등록했습니다.
- `uvx`를 설치했습니다.
- Vault 경로 `/mnt/f/ai-obsidian/지식창고` 아래 `Travel/2026_Oze_Trekking/` 폴더를 만들고 작업 파일을 복사했습니다.
- Obsidian Local REST API는 Windows 내부 `http://127.0.0.1:27123`에서 정상 응답합니다.
- WSL에서 Windows `127.0.0.1`로 직접 접근할 수 없어, `obsidian_mcp_proxy.py`를 통해 PowerShell 경유 REST 호출을 수행하도록 MCP 서버를 등록했습니다.
- `obsidian_mcp_proxy.py`는 수동 MCP 프로토콜 테스트에서 `obsidian_list_files_in_vault` 호출에 성공했습니다.
- Codex에 보이는 `Auth: Unsupported`는 이 서버가 stdio 프록시라서 정상입니다.
- 현재 실행 중인 Codex 대화 세션/비대화 세션은 새 로컬 MCP 도구를 즉시 노출하지 않아, Codex에서 직접 도구 호출하려면 세션 재시작이 필요할 수 있습니다.
- REST API 기준으로 `Travel/2026_Oze_Trekking/` 파일 목록과 `README.md` 내용 조회를 검증했습니다.

## Obsidian MCP 연결

### 필요한 작업

1. Obsidian 데스크톱 앱에서 대상 Vault를 엽니다.
2. Community plugins에서 `Local REST API` 플러그인을 설치하고 활성화합니다.
3. 플러그인 설정에서 API Key를 확인합니다.
4. MCP 클라이언트 설정에 `mcp-obsidian`을 등록합니다.
5. 기본 연결값을 확인합니다.
   - Host: `127.0.0.1`
   - Port: `27124`
   - API Key: Obsidian 플러그인에서 발급된 값
6. 연결 후 다음 동작을 테스트합니다.
   - Vault 파일 목록 조회
   - `Travel/2026_Oze_Trekking/` 폴더 생성
   - `00_original-itinerary.md` 내용 업로드
   - 검색 테스트: `오제`, `히우치가타케`, `준비물`

### 현재 등록된 Codex MCP 설정

```bash
codex mcp add obsidian \
  --env OBSIDIAN_API_KEY='<redacted>' \
  -- python3 /mnt/f/ai-app-dev/03-obsidian-notion/obsidian_mcp_proxy.py
```

이 환경에서는 Windows Obsidian Local REST API가 Windows의 `127.0.0.1`에만 바인딩됩니다. WSL의 `127.0.0.1`은 다른 네트워크 네임스페이스라 직접 접근이 되지 않아 PowerShell 경유 프록시를 사용합니다.

### 예시 설정

```json
{
  "mcpServers": {
    "mcp-obsidian": {
      "command": "uvx",
      "args": ["mcp-obsidian"],
      "env": {
        "OBSIDIAN_API_KEY": "<your_api_key_here>",
        "OBSIDIAN_HOST": "127.0.0.1",
        "OBSIDIAN_PORT": "27124"
      }
    }
  }
}
```

## Notion MCP 연결

### 권장 방식

Notion 공식 Remote MCP를 사용합니다.

```bash
claude mcp add --transport http notion https://mcp.notion.com/mcp
```

이후 MCP 클라이언트에서 OAuth 인증을 완료합니다.

### 필요한 작업

1. Notion MCP OAuth 인증 완료
2. 사용할 상위 페이지 지정
3. 다음 DB 생성
   - `2026 오제 트레킹 일정`
   - `2026 오제 트레킹 준비물`
   - `2026 오제 트레킹 확인 필요`
4. `02_itinerary-db.csv`를 일정 DB에 업로드
5. `03_packing-list.csv`를 준비물 DB에 업로드
6. 일정 DB의 준비물 컬럼을 준비물 DB Relation으로 바꾸는지 결정

## 연결 후 실행 순서

1. Obsidian에 이 폴더의 Markdown 파일을 업로드합니다.
2. Notion에 DB 3개를 생성합니다.
3. CSV 2개를 가져옵니다.
4. 확인 필요 항목을 체크하고 상태를 업데이트합니다.
5. 네이버 블로그 준비물 본문을 받으면 준비물 DB에 병합합니다.
