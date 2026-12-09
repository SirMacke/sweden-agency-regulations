import SweLaw.Kernel.Fault

/-!
# Findings in agency regulations, proved with the lean-swedish-law kernel

The SFS side (acts, paragraphs, their status, and `Evidence.check`) is GustavFredrikson/lean-swedish-law (CC0),
itself adapted from Lexifina's lean-romania-law. This file adds only what an agency regulation needs: a place in a
regulation outside SFS, and a finding that ties the quoted words to the evidence.

What `Finding.ok` establishes, checked by Lean's kernel:
* the quoted words contain the cited SFS number (`cites`), or the name of the cited balk;
* the evidence is of a proving kind (not a reading), and `Evidence.check` holds on the SFS structure: the cited act
  is not in force (`actInactive`), the cited paragraph exists and is not in force (`inactive`), or the cited act is in
  force and has no such paragraph (`noArt`).

It does not prove that the words were read right from the agency's text, or that the reference has no legal effect
(a transitional or redirect rule may still give it one). Each finding records which version of the text was read.
-/

namespace AgencyLaw
open SweLaw

/-- A place in an agency regulation. -/
structure Site where
  /-- collection prefix, e.g. "FFFS" -/
  coll : String
  /-- the base regulation, e.g. "FFFS 2007:17" -/
  reg : String
  /-- the provision, e.g. "4 kap. 11 §" -/
  prov : String
  /-- the text that was read, e.g. "consolidated through FFFS 2026:37" -/
  version : String
  url : String
  deriving Repr, Inhabited

structure Finding where
  id : String
  kind : FaultKind
  site : Site
  /-- the words, quoted from the regulation -/
  words : String
  /-- what the words must contain: the SFS number "1986:223" or a balk's name -/
  cites : String
  evidence : Evidence
  note : String := ""
  deriving Repr, Inhabited

def Finding.ok (f : Finding) : Bool :=
  !f.cites.isEmpty && infix? f.cites.toList f.words.toList && f.evidence.proves && f.evidence.check

end AgencyLaw
