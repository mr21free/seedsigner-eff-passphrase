from typing import List
from seedsigner.models.seed import Seed, ElectrumSeed, InvalidSeedException
from seedsigner.models.settings_definition import SettingsConstants



class SeedStorage:
    def __init__(self) -> None:
        self.seeds: List[Seed] = []
        self.pending_seed: Seed = None
        self._pending_mnemonic: List[str] = []
        self._pending_is_electrum : bool = False
        self._pending_passphrase_words: List[str] = []
        self._passphrase_entry_mode: str = None


    def set_pending_seed(self, seed: Seed):
        self.pending_seed = seed


    def get_pending_seed(self) -> Seed:
        return self.pending_seed


    def finalize_pending_seed(self) -> int:
        # Finally store the pending seed and return its index
        if self.pending_seed in self.seeds:
            index = self.seeds.index(self.pending_seed)
        else:
            self.seeds.append(self.pending_seed)
            index = len(self.seeds) - 1
        self.pending_seed = None
        return index


    def clear_pending_seed(self):
        self.pending_seed = None


    def validate_mnemonic(self, mnemonic: List[str]) -> bool:
        try:
            Seed(mnemonic=mnemonic)
        except InvalidSeedException as e:
            return False
        
        return True


    def num_seeds(self):
        return len(self.seeds)
    

    @property
    def pending_mnemonic(self) -> List[str]:
        # Always return a copy so that the internal List can't be altered
        return list(self._pending_mnemonic)


    @property
    def pending_mnemonic_length(self) -> int:
        return len(self._pending_mnemonic)


    def init_pending_mnemonic(self, num_words:int = 12, is_electrum:bool = False):
        self._pending_mnemonic = [None] * num_words
        self._pending_is_electrum = is_electrum


    def update_pending_mnemonic(self, word: str, index: int):
        """
        Replaces the nth word in the pending mnemonic.

        * may specify a negative `index` (e.g. -1 is the last word).
        """
        if index >= len(self._pending_mnemonic):
            raise Exception(f"index {index} is too high")
        self._pending_mnemonic[index] = word
    

    def get_pending_mnemonic_word(self, index: int) -> str:
        if index < len(self._pending_mnemonic):
            return self._pending_mnemonic[index]
        return None
    

    def get_pending_mnemonic_fingerprint(self, network: str = SettingsConstants.MAINNET) -> str:
        try:
            if self._pending_is_electrum:
                seed = ElectrumSeed(self._pending_mnemonic)
            else:
                seed = Seed(self._pending_mnemonic)
            return seed.get_fingerprint(network)
        except InvalidSeedException:
            return None


    def convert_pending_mnemonic_to_pending_seed(self):
        if self._pending_is_electrum:
            self.pending_seed = ElectrumSeed(self._pending_mnemonic)
        else:
            self.pending_seed = Seed(self._pending_mnemonic)
        self.discard_pending_mnemonic()
    

    def discard_pending_mnemonic(self):
        self._pending_mnemonic = []
        self._pending_is_electrum = False


    @property
    def pending_passphrase_words(self) -> List[str]:
        # Always return a copy so that the internal List can't be altered
        return list(self._pending_passphrase_words)


    @property
    def pending_passphrase_words_length(self) -> int:
        return len(self._pending_passphrase_words)


    def init_pending_passphrase_words(self, num_words: int = 8, initial_words: List[str] = None):
        """
        `initial_words`, if provided, pre-seeds the pending words (e.g. when re-editing
        an existing EFF-wordlist-built passphrase); its length determines `num_words`.
        """
        if initial_words:
            self._pending_passphrase_words = list(initial_words)
        else:
            self._pending_passphrase_words = [None] * num_words


    def update_pending_passphrase_word(self, word: str, index: int):
        """
        Replaces the nth word in the pending passphrase.

        * may specify a negative `index` (e.g. -1 is the last word).
        """
        if index >= len(self._pending_passphrase_words):
            raise Exception(f"index {index} is too high")
        self._pending_passphrase_words[index] = word


    def get_pending_passphrase_word(self, index: int) -> str:
        if index < len(self._pending_passphrase_words):
            return self._pending_passphrase_words[index]
        return None


    def build_passphrase_from_pending_words(self) -> str:
        return " ".join(self._pending_passphrase_words)


    def discard_pending_passphrase_words(self):
        self._pending_passphrase_words = []


    def set_passphrase_entry_mode(self, mode: str):
        self._passphrase_entry_mode = mode


    def get_passphrase_entry_mode(self) -> str:
        return self._passphrase_entry_mode
