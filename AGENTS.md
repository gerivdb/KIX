# AGENTS.md — KIX (L2-PLATFORM)

## Rôle de la strate

KIX est le coordinateur de runners, daemons et processus résidents pour l'écosystème ENV2. Il fournit le bootstrap, le watchdog, l'arbitre git, et la surveillance des processus (zombie monitor, preflight singleton).

## Chemins critiques (à utiliser tels quels — pas de substitution)

| Élément | Chemin absolu | Rôle |
|---------|---------------|------|
| KIX repo | `D:\DO\WEB\TOOLS\L2-PLATFORM\KIX` | Racine du repo KIX |
| Outils KIX | `D:\DO\WEB\TOOLS\L2-PLATFORM\KIX\tools\` | git_arbiter, perimeter-awareness, trix_gate |
| Scripts daemon watchdog | `D:\DO\WEB\TOOLS\L1-INFRA\KIX\scripts\daemon_watchdog.py` | Surveillance des daemons |
| Binaire git_arbiter | `D:\DO\WEB\TOOLS\L2-PLATFORM\KIX\tools\git_arbiter.exe` | Arbitre de locks git |
| Binaire q243_bench | `D:\DO\WEB\TOOLS\L4-TOOLS\PIANO\zig-out\bin\q243_bench.exe` | Benchmark Q243 (PIANO) |

## Règle Win32 Hidden Window (obligatoire)

Tout sous-processus Windows lancé par KIX doit utiliser `CREATE_NO_WINDOW` et `-WindowStyle Hidden` pour PowerShell. Interdiction de lancer des fenêtres console visibles.

## Règle Win32 Singleton Bind (obligatoire)

Avant tout bind de port TCP, effectuer un preflight singleton :
```powershell
curl -sI --max-time 2 "http://127.0.0.1:<port>/health"
```
Si un homonyme répond, exit code 2 avec message de diagnostic.

## Contraintes ENV2

- Hardware : dual Xeon E5620, SSE4.2, pas d'AVX2, pas de GPU, 24 Go DDR3
- Pas de `--enable-c-decoder` dans llux.exe : flag d'aide uniquement
- Preflight 25% RAM max : utiliser `--ggml-mem 4096` pour LLUX
- BDCP : pas de mode FREE, accès réseau uniquement via CDP (port 9222)

## Gouvernance

Toute modification de binaire > 1 Mo doit passer par `adr_gatekeeper.ps1` :
```powershell
pwsh -NoProfile -ExecutionPolicy Bypass -File "D:\DO\WEB\TOOLS\L0-CANON\GOVERNANCE-HUB\scripts\adr_gatekeeper.ps1" -RepoPath <chemin> -ActionType modify_binary
```

## Références

- `GOVERNANCE-HUB/AGENTS.md` : protocole de souveraineté ENV2 et gates ADR
- `LLUX/AGENTS.md` : règles apprises LLUX
- `PIANO/AGENTS.md` : pipeline de conversion GGUF → Q243
- `VEX/AGENTS.md` : gestionnaire de daemons citoyens
