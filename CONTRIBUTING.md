# Contributing to F114CLAUDE

F114CLAUDE is built by a small team that takes Solana token analysis seriously.

## How to Contribute

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Make your changes with tests
4. Run the test suite: `pytest tests/ -v`
5. Submit a pull request

## Code Standards

- All new logic must have corresponding tests
- Tests must pass without an API key (heuristic fallback required)
- No hardcoded mock return values in analysis functions
- Follow conventional commits: `feat:`, `fix:`, `test:`, `docs:`

## Contributors

- [sol_wright](https://github.com/sol_wright) — narrative engine, signal analysis
- [mira_kael](https://github.com/mira_kael) — chain agent, RPC integration
- [hex_voss](https://github.com/hex_voss) — hype analyzer, rug detector
- [nujar00t](https://github.com/nujar00t) — architecture, CLI, dashboard

## Questions

Open an issue. We read them.
