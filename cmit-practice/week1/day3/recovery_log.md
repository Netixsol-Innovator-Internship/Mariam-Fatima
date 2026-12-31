# Recovery log (Task 7)

| Field | Entry |
|---|---|
| Date | 31 December 2026 |
| Where | Install cell of the notebook, before Task 1 |
| Cause | `pip install -U` upgraded `huggingface-hub` to 2.8.0. The installed `datasets 5.0.1` only accepts versions below 2.0. |
| Fix | Added `"huggingface-hub>=1.0,<2.0"` to the install command, then restarted the session. |
| Proof | The saved notebook shows no error from the install cell. The setup cell printed `huggingface_hub 1.33.0` and `transformers 5.24.1`, and both models answered all 10 questions. |
| Prevention | Give shared packages an upper version limit and read install messages before continuing. |

## Exact error
```
ERROR: pip's dependency resolver does not currently take into account all the packages that are installed. This behaviour is the source of the following dependency conflicts.
datasets 5.0.1 requires huggingface-hub<2.0,>=0.25.0, but you have huggingface-hub 2.8.0 which is incompatible.
```

## Fixed command
```
!pip install -q -U "transformers>=5.2" accelerate "huggingface-hub>=1.0,<2.0"
```

## In simple words
Python programs are built from packages, and packages depend on each other. Upgrading one to a very new version can break another that expects an older one. Limiting the version keeps them compatible.
