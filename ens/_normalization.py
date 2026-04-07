from enum import (
    Enum,
)
import json
import os
from typing import (
    Any,
    Literal,
)

from pyunormalize import (
    NFC,
    NFD,
)

from .exceptions import (
    InvalidName,
)

# -- setup -- #


def _json_list_mapping_to_dict(
    f: dict[str, Any],
    list_mapped_key: str,
) -> dict[str, Any]:
    """
    Takes a `[key, [value]]` mapping from the original ENS spec json files and turns it
    into a `{key: value}` mapping.
    """
    pass


# get the normalization spec json files downloaded from links in ENSIP-15
# https://docs.ens.domains/ens-improvement-proposals/ensip-15-normalization-standard
specs_dir_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "specs"))
with open(os.path.join(specs_dir_path, "normalization_spec.json")) as spec:
    f = json.load(spec)

    NORMALIZATION_SPEC = _json_list_mapping_to_dict(f, "mapped")
    # clean `FE0F` (65039) from entries since it's optional
    for e in NORMALIZATION_SPEC["emoji"]:
        if 65039 in e:
            for _ in range(e.count(65039)):
                e.remove(65039)

with open(os.path.join(specs_dir_path, "nf.json")) as nf:
    f = json.load(nf)
    NF = _json_list_mapping_to_dict(f, "decomp")


# --- Classes -- #


class TokenType(Enum):
    EMOJI = "emoji"
    TEXT = "text"


class Token:
    type: Literal[TokenType.TEXT, TokenType.EMOJI]
    _original_text: str
    _original_codepoints: list[int]
    _normalized_codepoints: list[int] | None = None

    restricted: bool = False

    def __init__(self, codepoints: list[int]) -> None:
        self._original_codepoints = codepoints
        self._original_text = "".join(chr(cp) for cp in codepoints)

    @property
    def codepoints(self) -> list[int]:
        pass

    @property
    def text(self) -> str:
        return _codepoints_to_text(self.codepoints)


class EmojiToken(Token):
    type: Literal[TokenType.EMOJI] = TokenType.EMOJI


class TextToken(Token):
    type: Literal[TokenType.TEXT] = TokenType.TEXT


class Label:
    type: str
    tokens: list[Token]

    def __init__(
        self,
        type: str = None,
        tokens: list[Token] = None,
    ) -> None:
        self.type = type
        self.tokens = tokens

    @property
    def text(self) -> str:
        if not self.tokens:
            return ""

        return "".join(token.text for token in self.tokens)


class ENSNormalizedName:
    labels: list[Label]

    def __init__(self, normalized_labels: list[Label]) -> None:
        self.labels = normalized_labels

    @property
    def as_text(self) -> str:
        pass


# -----

GROUP_COMBINED_VALID_CPS = []
for d in NORMALIZATION_SPEC["groups"]:
    GROUP_COMBINED_VALID_CPS.extend(d["primary"])
    GROUP_COMBINED_VALID_CPS.extend(d["secondary"])

VALID_BY_GROUPS = {
    d["name"]: set(d["primary"] + d["secondary"]) for d in NORMALIZATION_SPEC["groups"]
}


def _extract_valid_codepoints() -> set[int]:
    all_valid = set()
    for _name, valid_cps in VALID_BY_GROUPS.items():
        all_valid.update(valid_cps)
    all_valid.update(map(ord, NFD("".join(map(chr, all_valid)))))
    return all_valid


def _construct_whole_confusable_map() -> dict[int, set[str]]:
    """
    Create a mapping, per confusable, that contains all the groups in the cp's whole
    confusable excluding the confusable extent of the cp itself - as per the spec at
    https://docs.ens.domains/ens-improvement-proposals/ensip-15-normalization-standard
    """
    whole_map: dict[int, set[str]] = {}
    for whole in NORMALIZATION_SPEC["wholes"]:
        whole_confusables: set[int] = set(whole["valid"] + whole["confused"])
        confusable_extents: list[tuple[set[int], set[str]]] = []

        for confusable_cp in whole_confusables:
            # create confusable extents for all whole confusables
            groups: set[str] = set()
            for gn, gv in VALID_BY_GROUPS.items():
                if confusable_cp in gv:
                    groups.add(gn)

            if len(confusable_extents) == 0:
                confusable_extents.append(({confusable_cp}, groups))
            else:
                extent_exists = False
                for entry in confusable_extents:
                    if any(g in entry[1] for g in groups):
                        extent_exists = True
                        entry[0].update({confusable_cp})
                        entry[1].update(groups)
                        break

                if not extent_exists:
                    confusable_extents.append(({confusable_cp}, groups))

        for confusable_cp in whole_confusables:
            confusable_cp_extent_groups: set[str] = set()

            if confusable_cp in whole["confused"]:
                whole_map[confusable_cp] = set()
                for ce in confusable_extents:
                    if confusable_cp in ce[0]:
                        confusable_cp_extent_groups.update(ce[1])
                    else:
                        whole_map[confusable_cp].update(ce[1])

                # remove the groups from confusable_cp's confusable extent
                whole_map[confusable_cp] = whole_map[confusable_cp].difference(
                    confusable_cp_extent_groups
                )

    return whole_map


WHOLE_CONFUSABLE_MAP = _construct_whole_confusable_map()
VALID_CODEPOINTS = _extract_valid_codepoints()
MAX_LEN_EMOJI_PATTERN = max(len(e) for e in NORMALIZATION_SPEC["emoji"])
NSM_MAX = NORMALIZATION_SPEC["nsm_max"]


def _is_fenced(cp: int) -> bool:
    pass


def _codepoints_to_text(cps: list[list[int]] | list[int]) -> str:
    pass


def _validate_tokens_and_get_label_type(tokens: list[Token]) -> str:
    """
    Validate tokens and return the label type.

    :param List[Token] tokens: the tokens to validate
    :raises InvalidName: if any of the tokens are invalid
    """
    pass


def _build_and_validate_label_from_tokens(tokens: list[Token]) -> Label:
    pass


def _buffer_codepoints_to_chars(buffer: list[int] | list[list[int]]) -> str:
    pass


# -----


def normalize_name_ensip15(name: str) -> ENSNormalizedName:
    """
    Normalize an ENS name according to ENSIP-15
    https://docs.ens.domains/ens-improvement-proposals/ensip-15-normalization-standard

    :param str name: the dot-separated ENS name
    :raises InvalidName: if ``name`` has invalid syntax
    """
    pass
