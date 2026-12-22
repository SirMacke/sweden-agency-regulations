import AgencyLaw.Test
import AgencyLaw.Municipal.Check

namespace AgencyLaw.Municipal.Test
open AgencyLaw.Test

def missing : Claim :=
  ⟨mk "3 kap. 3 a–c §§ (2000:1)" "2000:1" (.noArt cat 0 "sfs-2000-1" "3:3b"), "3 kap. 3 a–c §§"⟩

example : missing.ok = true := by decide +kernel
example : (Claim.mk missing.finding "3 kap. 3 b §").ok = false := by decide +kernel
example : designates "3 kap. 3 a–c §§" "3:3d" = false := by decide +kernel
example : designates "3 Kap. 4 a §" "3:4a" = true := by decide +kernel
example : designates "3 kap. 4 a §" "2:4a" = false := by decide +kernel
example : (Claim.mk (mk "1990: 1" "1990: 1" (.actInactive cat 1 "sfs-1990-1")) "").ok = true := by decide +kernel
example : (Claim.mk (mk "1990:2" "1990:2" (.actInactive cat 1 "sfs-1990-1")) "").ok = false := by decide +kernel
example : actKey "1971.511" = "sfs-1971-511".toList := by decide +kernel

end AgencyLaw.Municipal.Test
