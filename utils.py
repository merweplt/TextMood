"""Sözlük tabanlı Türkçe duygu analizi."""
import re

# Kelimeler ek alabildiği için kökün başı aranır: "mutlu" -> "mutluyum", "mutluydum"
POSITIVE_WORDS = (
    "mutlu", "heyecanlı", "sevinçli", "iyi", "harika", "güzel", "keyifli", "neşeli",
    "huzurlu", "mükemmel", "muhteşem", "şahane", "başarılı", "eğlenceli",
)
NEGATIVE_WORDS = (
    "üzgün", "sinirli", "kötü", "mutsuz", "endişeli", "bozuk", "berbat", "korkunç",
    "keyifsiz", "huzursuz", "başarısız", "yorgun", "kızgın", "sıkıcı",
)

# Fiillerde olumsuzluk kelimenin içindedir: "sevdim" / "sevmedim"
POSITIVE_VERBS = ("sev", "beğen", "eğlen", "bayıl")
NEGATIVE_VERBS = ("kork", "üzül", "kahrol", "sıkıl", "bunal")
# Tek başına duygu taşımaz ama olumsuzu önceki kelimeyi çevirir: "mutlu hissetmiyorum"
HELPER_VERBS = ("ol", "hisset", "git", "geç")

AFFIRMATIVE_SUFFIX = r"(?:[dt][ıiuü]|[ıiuü]yor|[ae]r|[ıiuü]r|m[ıiuü]ş|[ae]c[ae])"
NEGATIVE_SUFFIX = r"(?:m[ıiuü]yor|m[ae](?:d[ıi]|z|m$|m[ıi]ş|y[ae]c|s[ae]))"

# Olumsuzluk en fazla bu kadar kelime geriye bakar: "iyi bir gün değil"
NEGATION_WINDOW = 3


def turkish_lower(text):
    """str.lower() Türkçedeki I/ı ve İ/i harflerini yanlış çevirir."""
    return text.replace("I", "ı").replace("İ", "i").lower()


def _verb_matches(word, verbs, suffix):
    return re.match(rf"(?:{'|'.join(verbs)}){suffix}", word) is not None


def _word_score(word):
    if word.startswith(POSITIVE_WORDS) or _verb_matches(word, POSITIVE_VERBS, AFFIRMATIVE_SUFFIX):
        return 1
    if word.startswith(NEGATIVE_WORDS) or _verb_matches(word, NEGATIVE_VERBS, AFFIRMATIVE_SUFFIX):
        return -1
    if _verb_matches(word, POSITIVE_VERBS, NEGATIVE_SUFFIX):
        return -1
    if _verb_matches(word, NEGATIVE_VERBS, NEGATIVE_SUFFIX):
        return 1
    return 0


def _is_negator(words, index):
    word = words[index]
    if word.startswith(("değil", "degil")):
        # "Güzel değil mi?" olumsuz değil, onay sorusudur.
        next_word = words[index + 1] if index + 1 < len(words) else ""
        return not re.match(r"mi(?:$|y)", next_word)
    return _verb_matches(word, HELPER_VERBS, NEGATIVE_SUFFIX)


def mood_score(text):
    """Pozitif cümlede 0'dan büyük, negatif cümlede 0'dan küçük bir sayı döndürür."""
    total = 0
    # Olumsuzluk yalnızca kendi cümle parçasını etkiler.
    for clause in re.split(r"[.,;:!?\n]|\b(?:ama|fakat|ancak)\b", turkish_lower(text)):
        words = re.findall(r"\w+", clause)
        scores = [_word_score(word) for word in words]
        for i in range(len(words)):
            if not _is_negator(words, i):
                continue
            for j in range(i - 1, max(i - 1 - NEGATION_WINDOW, -1), -1):
                if scores[j] != 0:
                    scores[j] = -scores[j]
                    break
        total += sum(scores)
    return total


def analyze_mood(text):
    score = mood_score(text)
    if score > 0:
        return "Pozitif 😊 - Harika hissediyorsun!"
    if score < 0:
        return "Negatif 😞 - Moralin bozuk gibi..."
    return "Nötr 😐 - Normal bir gün"
