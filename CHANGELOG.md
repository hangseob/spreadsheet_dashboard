# Changelog

All notable changes to this project will be documented in this file.

## [1.0.0] - 2025-12-29

### 🎉 Initial Release

#### Added
- **Backend (Flask)**
  - REST API 서버 구현
  - QuantLib 기반 IRS bootstrapping 계산기
  - SQLite 데이터베이스 연동
  - 2025년 11월 KRW IRS 샘플 데이터 (20 영업일)
  - CORS 지원

- **Frontend (React)**
  - 웹 기반 대시보드 UI
  - Handsontable 스프레드시트 컴포넌트
  - Chart.js를 이용한 금리 곡선 시각화
  - 엑셀 복사/붙여넣기 지원
  - 반응형 디자인

- **Features**
  - 날짜별 금리 데이터 조회
  - 실시간 데이터 편집
  - Zero Rate 계산
  - Instantaneous Forward Rate 계산
  - Discount Factor 계산
  - 대화형 차트

- **Documentation**
  - README.md - 프로젝트 개요
  - QUICKSTART.md - 빠른 시작 가이드
  - USAGE_GUIDE.md - 상세 사용 가이드
  - API_DOCUMENTATION.md - API 레퍼런스
  - PROJECT_SUMMARY.md - 기술 요약

- **Scripts**
  - setup.bat - 초기 설정 자동화
  - run_all.bat - 모든 서비스 실행
  - start_backend.bat - Backend 실행
  - start_frontend.bat - Frontend 실행

#### Technical Details
- Python 3.12+ 지원
- QuantLib 1.32 통합
- Piecewise Log-Cubic Discount Curve 방식
- Actual/365 Fixed day count convention
- Modified Following business convention

#### Database Schema
- `irs_rates` 테이블
  - 일자별 금리 데이터 저장
  - 13개 만기 구조 지원
  - UNIQUE 제약조건 (date, tenor)

---

## [Unreleased]

### Planned Features
- 여러 통화 지원 (USD, EUR, JPY)
- 히스토리컬 데이터 차트
- 금리 곡선 비교 기능
- 데이터 내보내기 (Excel, CSV)
- 실시간 시장 데이터 연동
- 사용자 인증 시스템
- WebSocket 실시간 업데이트
- Docker 컨테이너화
- 단위 테스트 및 통합 테스트
- CI/CD 파이프라인

---

## Version History

### Version Naming Convention
- **Major.Minor.Patch** (Semantic Versioning)
- Major: Breaking changes
- Minor: New features (backward compatible)
- Patch: Bug fixes

### Release Notes Format
- 🎉 Initial Release
- ✨ New Features
- 🐛 Bug Fixes
- 🔧 Improvements
- 📚 Documentation
- 🚨 Breaking Changes
- 🗑️ Deprecated

---

## Contributing

When contributing to this project, please:
1. Update this CHANGELOG.md
2. Follow the version naming convention
3. Document all notable changes
4. Include migration guides for breaking changes

