# Working on wire trunking

Read the [build guide](README_AI.md) and the relevant [source definition](config/part_details/README.md) first. Each printable design has one full taxonomy ID and one editable `config/part_details/<id>/working.yaml`. Keep dimensions, tolerances, fit checks, hardware and references with that definition. Keep published catalogue order and printed piece indexes stable.

Use named empty lists with one explicit append per dictionary. Set editable keyword defaults at the top of each routine. Keep population, OOMP materialisation and the individual working modules separate. Wire new outputs into `action_make_all.py`. Use the shared OOBB presentation colours and printer settings. Publish standalone files for each physical piece alongside the combined kit.

Run `python action_generate_readmes.py` to refresh the documentation. Keep handwritten notes outside the generated markers in the root and part README pairs. Edit the templates and definitions for repeatable changes. The contents of `parts_source/` and `parts/` are generated.
