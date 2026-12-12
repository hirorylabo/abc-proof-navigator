# From a Navigator record to Lean

[日本語ガイド](https://github.com/hirorylabo/iut-proof-explorer/blob/e6f465051011b4cd93c0094abeaf7fa24314cc9c/docs/ja.md) · [Track A](data/track/iut.yaml) · [Problem 8](data/task/iut-p8.yaml) · [Source and revision](data/source/hirorylabo-iut-proof-explorer.yaml)

## Why can the gap be positive and zero?

Fix the same initial Θ-data `D` in the formalization. Each row uses its own family of allowed automorphisms. The gap depends on that choice. Follow the links from the mathematical claim to the record of its formalization and on to the exact line of Lean.

| Family | Claim in Navigator | Formalization | IUT Proof Explorer |
|---|---|---|---|
| Enlarged `tensorAut` | [Strictly positive](data/claim/iut-tensor-gap.yaml) | [Record](data/formalization/iut-tensor-gap.yaml) | [`gap_pos`](https://github.com/hirorylabo/iut-proof-explorer/blob/e6f465051011b4cd93c0094abeaf7fa24314cc9c/Iut/WallEquiv/Ind2Orbit.lean#L1626) |
| Factor automorphisms preserving each open sublattice | [Zero](data/claim/iut-open-stable-gap.yaml) | [Record](data/formalization/iut-open-stable-gap.yaml) | [`gapOpenStable_eq_zero`](https://github.com/hirorylabo/iut-proof-explorer/blob/e6f465051011b4cd93c0094abeaf7fa24314cc9c/Iut/WallEquiv/Ind2Fidelity.lean#L300) |
| Image of the local `Ism` actions | [Zero is an open target](data/claim/iut-ism-gap.yaml) | [Record](data/formalization/iut-ism-gap.yaml) | [`GapIsmStatement`](https://github.com/hirorylabo/iut-proof-explorer/blob/e6f465051011b4cd93c0094abeaf7fa24314cc9c/Iut/WallEquiv/IsmStatements.lean#L177) |

同じ初期 Θ データでも、許す自己同型の範囲が変わると差の定義が変わります。上の2行にはそれぞれ定理があります。3行目は未解決の目標です。2行目の結果を使うには、原論文に関連する作用と各因子の自己同型の関係を確認する必要があります。

## What remains in Problem 8(c)?

- **Steps 1 and 2.** [Compare the two definitions of Ism](data/claim/iut-ism-to-reconstruction.yaml) and [follow the logarithmic action on subgroups](data/claim/iut-ism-log-shell.yaml).
- **Step 3.** For a finite extension of ℚₚ, the logarithmic action [commutes with scalar multiplication](data/claim/iut-ism-linearity.yaml). The [formalization record](data/formalization/iut-ism-linearity.yaml) identifies [`ismLogEquiv_smul`](https://github.com/hirorylabo/iut-proof-explorer/blob/e6f465051011b4cd93c0094abeaf7fa24314cc9c/Iut/WallEquiv/IsmLinear.lean#L225).
- **Step 4 is open.** Does each action induce an automorphism on the corresponding factor that preserves the required open sublattices? [Read the quantifiers](data/claim/iut-ism-factor-transport.yaml) and [the formalization record](data/formalization/iut-ism-factor-transport.yaml). [`IsmFactorStatement`](https://github.com/hirorylabo/iut-proof-explorer/blob/e6f465051011b4cd93c0094abeaf7fa24314cc9c/Iut/WallEquiv/IsmStatements.lean#L124) and `GapIsmStatement` are definitions of propositions. Both targets remain open.

Before proposing a route, read [a failed inclusion of automorphism families](data/attempt/iut-unit-scalars-inside-field-aut.yaml) and [the fixed-coordinate comparison](https://github.com/hirorylabo/iut-proof-explorer/blob/e6f465051011b4cd93c0094abeaf7fa24314cc9c/prior-art/reviews.md#p8-fixed-ism).

## Where does abc enter?

The [Comparator solution](https://github.com/hirorylabo/iut-proof-explorer/blob/e6f465051011b4cd93c0094abeaf7fa24314cc9c/Comparator/Solution.lean) checks `Iut.Cor312VariantHolds → _root_.ABC`. The antecedent is [a universal hypothesis](data/claim/iut-cor312-variant.yaml). The [consequent](data/claim/abc-finiteness.yaml) uses a finite exceptional set. Neither of the two gap theorems above supplies the missing premise.

## Compare two checkouts

Use an IUT Proof Explorer Git checkout containing commit `e6f465051011b4cd93c0094abeaf7fa24314cc9c`. The [Git bundle](https://github.com/hirorylabo/iut-proof-explorer/releases/download/v0.1.0-beta/iut-proof-explorer-2026-12-12.bundle) also works. Clone it into a sibling directory named `iut-proof-explorer`. From Navigator, after the [Python setup](README.md#check-the-data), run

```sh
python3 scripts/check_iut_snapshot.py ../iut-proof-explorer
```

The script reads committed Git objects offline. It checks the registry, revision, toolchain, library pins, declaration spellings in source files and attempt references. It cannot establish the types or logical dependencies of declarations. To inspect types with Lean, follow [the companion setup](https://github.com/hirorylabo/iut-proof-explorer/blob/e6f465051011b4cd93c0094abeaf7fa24314cc9c/.github/README.md) at the pinned commit and run the following from the IUT directory.

```sh
lake env lean --stdin <<'LEAN'
import Iut
#check Iut.WallEquiv.IsmLinear.ismLogEquiv_smul
#check Iut.WallEquiv.IsmStatements.IsmFactorStatement
#check Iut.WallEquiv.IsmStatements.GapIsmStatement
LEAN
```

The two open statements return `Prop`. A type inspection uses the installed build outputs. Navigator does not record this as a kernel audit. The [companion release notes](https://github.com/hirorylabo/iut-proof-explorer/blob/e6f465051011b4cd93c0094abeaf7fa24314cc9c/RELEASE_NOTES.md#known-limitations) describe the Lean 4.32.0 pin and verification limits.
