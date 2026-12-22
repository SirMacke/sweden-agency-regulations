import AgencyLaw.Kernel

/-!
Municipal findings use the same evidence check as agency findings. Additionally
bind the literal citation to the catalogue key, and a missing section to its
printed designation. The mapping of the two reviewed names and the reading
of cross-references in context are editorial inputs.
-/
namespace AgencyLaw.Municipal
open SweLaw

def actKey (s : String) : List Char :=
  if s == "renhållningslagen" then "sfs-1979-596".toList
  else if s == "lagen om tillfällig försäljning" then "sfs-1990-1183".toList
  else if s == "1971.511" then "sfs-1971-511".toList
  else "sfs-".toList ++ (s.toList.filter (· != ' ')).map fun c => if c == ':' then '-' else c

def designates (marker article : String) : Bool :=
  let compact := marker.toList.filter (fun c => c != ' ' && c != '.')
  let normalized := compact.map fun c => if c == 'K' then 'k' else c
  match article.toList with
  | ch :: ':' :: part =>
    normalized == (ch :: "kap".toList ++ part ++ ['§']) ||
    (normalized == "3kap3a–c§§".toList && ["3:3a", "3:3b", "3:3c"].contains article)
  | _ => false

structure Claim where
  finding : Finding
  marker : String

def Claim.ok (c : Claim) : Bool :=
  let f := c.finding
  f.ok && match f.evidence with
  | .actInactive _ _ id => c.marker.isEmpty && actKey f.cites == id.toList
  | .noArt _ _ id art => actKey f.cites == id.toList &&
      designates c.marker art && infix? c.marker.toList f.words.toList
  | _ => false

end AgencyLaw.Municipal
