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

/-- The paragraph exists in SweLaw. Its text in the pinned Lexifina snapshot
    supplies the date that SweLaw's structural catalogue does not encode.
    We check only this paragraph, its printed commencement marker, and this
    snapshot. Supersession of the earlier wording is a separate review. -/
structure FutureWording where
  loc : Loc
  source : String
  heading : String
  snapshot : Nat
  effective : Nat

def FutureWording.ok (w : FutureWording) : Bool :=
  w.loc.valid && w.loc.act == "sfs-2020-614" && w.loc.art == "4:8" &&
  w.source == "2020/614/kap-4/8.md" &&
  w.heading.toList == "8 § /Träder i kraft I:2028-01-01/".toList &&
  w.snapshot == 20261028 && w.effective == 20280101 &&
  decide (w.snapshot < w.effective)

structure FutureClaim where
  id : String
  site : Site
  words : String
  cites : String
  marker : String
  note : String

/-- Only the reviewed variants of this citation are accepted. Where the SFS
    number is absent, attribution by title and chapter is editorial. -/
def FutureClaim.ok (c : FutureClaim) : Bool :=
  (c.cites == "2020:614" || c.cites == "avfallsförordningen") &&
  infix? c.cites.toList c.words.toList &&
  (designates c.marker "4:8" || c.marker == "4 kapitlet 8 §" || c.marker == "4 kap 8-9§§") &&
  infix? c.marker.toList c.words.toList

/-- Two distinct excerpts of the same edition. The rule's text names the
    ordinance, and the introductory text prints its number. The inference
    that the two references denote the same act remains editorial. -/
structure ContextClaim where
  anchor : Claim
  operative : String
  marker : String

def ContextClaim.ok (c : ContextClaim) : Bool :=
  c.anchor.ok && c.anchor.finding.cites == "2011:927" &&
  infix? "avfallsförordningen (2011:927)".toList c.anchor.finding.words.toList &&
  (c.marker == "bilaga 4 till avfallsförordningen" ||
   c.marker == "Avfallsförordningen 74§ 4p." ||
   c.marker == "12 § Avfallsförordningen" || c.marker == "24 § Avfallsförordningen") &&
  infix? c.marker.toList c.operative.toList

end AgencyLaw.Municipal
