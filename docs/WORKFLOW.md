# 작업 방식 (Issue → Branch → PR)

> **규칙:** 모든 변경은 이슈 단위로 관리하며, `main` 브랜치에는 직접 커밋하지 않고 PR로만 반영합니다.

## 순서

1. **이슈 생성**: 할 일을 이슈로 등록합니다. (예: `#3`)
2. **브랜치 생성**: 최신 `main`에서 이슈 번호로 브랜치를 만듭니다.
   ```
   git checkout main
   git pull
   git checkout -b issue-<번호>-<짧은-설명>
   ```
3. **커밋 & 푸시**: 커밋 메시지에 이슈 번호를 적습니다.
   ```
   git add -A
   git commit -m "작업 내용 (#<번호>)"
   git push -u origin issue-<번호>-<짧은-설명>
   ```
4. **PR 생성**: 본문에 `Closes #<번호>`를 넣으면 머지 시 이슈가 자동으로 닫힙니다.
5. **확인 & 머지**: PR의 **Files changed**에서 변경을 확인한 뒤 **Merge pull request**를 누릅니다.
6. **정리**: 머지 후 브랜치를 삭제하고 로컬을 최신 `main`으로 맞춥니다.
   ```
   git checkout main
   git pull
   git branch -d issue-<번호>-<짧은-설명>
   ```

## 머지 후 브랜치 정리

작업(이슈) 브랜치는 머지가 끝나면 **삭제하는 것이 원칙**입니다.

- 커밋은 이미 `main`에 들어갔으므로 코드와 기록은 사라지지 않습니다.
- PR 페이지에 변경 내역과 리뷰가 그대로 남고, 필요하면 **Restore branch**로 되살릴 수 있습니다.
- 끝난 브랜치를 남겨두면 진행 중인 작업과 구분하기 어려워집니다.
- `main`처럼 계속 유지하는 브랜치는 삭제하지 않습니다.

### GitHub(원격) 브랜치 삭제

| 방법 | 위치 |
|---|---|
| 머지 직후 | 머지 완료 메시지 옆 **Delete branch** 버튼 |
| 나중에 PR에서 | 머지된 PR 하단의 **Delete branch** 버튼 |
| 브랜치 목록에서 | 저장소 첫 화면 **Branches** → 해당 브랜치의 🗑️ 아이콘 |
| 자동 (권장) | **Settings → General → Pull Requests → Automatically delete head branches** 체크 |

### 로컬 브랜치 삭제

GitHub에서 지워도 내 PC의 브랜치는 남으므로 따로 정리합니다.

```
git checkout main
git pull
git branch -d issue-<번호>-<짧은-설명>
git fetch -p
```

## 참고

- 비밀키가 들어 있는 `.env`는 `.gitignore`로 제외되어 있습니다. 절대 커밋하지 않습니다.
- 혼자 쓰는 저장소이므로 PR 작성자가 직접 머지합니다. (GitHub는 본인 PR의 Approve를 허용하지 않습니다.)
