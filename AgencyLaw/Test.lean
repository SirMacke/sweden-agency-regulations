import AgencyLaw.Kernel

/-!
# Negative tests on a tiny stub catalogue

`Finding.ok` must be false for wrong claims. The stub has one act in force (with paragraph 1 in force and paragraph 2
repealed) and one repealed act. Each wrong claim below is checked to evaluate to `false`, and each right one to `true`.
Kept small on purpose: deciding a false claim against lean-swedish-law's large buckets is very costly (see README).
-/

namespace AgencyLaw.Test
open SweLaw AgencyLaw

def live : Act := ⟨"sfs-2000-1", .inForce, 2000, [⟨"1", .inForce, [("st-1", .inForce)]⟩, ⟨"2", .repealed, []⟩]⟩
def gone : Act := ⟨"sfs-1990-1", .repealed, 1990, []⟩
def cat : List Act := [live, gone]

def site : Site := ⟨"TEST", "TEST 2026:1", "1 §", "stub", ""⟩
def mk (words cites : String) (e : Evidence) : Finding := ⟨"t", .refToInactive, site, words, cites, e, ""⟩

-- right claims hold
theorem act_gone : (mk "lagen (1990:1)" "1990:1" (.actInactive cat 1 "sfs-1990-1")).ok = true := by decide +kernel
theorem par_gone : (mk "2 § lagen (2000:1)" "2000:1"
    (.inactive ⟨cat, 0, "sfs-2000-1", some 1, "2", "", none⟩)).ok = true := by decide +kernel
theorem par_missing : (mk "7 § lagen (2000:1)" "2000:1" (.noArt cat 0 "sfs-2000-1" "7")).ok = true := by decide +kernel

-- wrong claims fail
theorem act_in_force : (mk "lagen (2000:1)" "2000:1" (.actInactive cat 0 "sfs-2000-1")).ok = false := by decide +kernel
theorem par_in_force : (mk "1 § lagen (2000:1)" "2000:1"
    (.inactive ⟨cat, 0, "sfs-2000-1", some 0, "1", "", none⟩)).ok = false := by decide +kernel
theorem par_exists : (mk "1 § lagen (2000:1)" "2000:1" (.noArt cat 0 "sfs-2000-1" "1")).ok = false := by decide +kernel
theorem words_dont_cite : (mk "lagen (1991:1)" "1990:1" (.actInactive cat 1 "sfs-1990-1")).ok = false := by decide +kernel
theorem wrong_position : (mk "lagen (1990:1)" "1990:1" (.actInactive cat 0 "sfs-1990-1")).ok = false := by decide +kernel
theorem reading_not_proof : (mk "lagen (1990:1)" "1990:1" (.reading "x" "y")).ok = false := by decide +kernel

end AgencyLaw.Test
