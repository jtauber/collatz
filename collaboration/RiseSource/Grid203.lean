import RiseSource.Entry203
import RiseSource.Band203Part01
import RiseSource.Band203Part02
import RiseSource.Band203Part03
import RiseSource.Band203Part04
import RiseSource.Band203Part05
import RiseSource.Band203Part06
import RiseSource.Band203Part07
import RiseSource.Band203Part08
import RiseSource.Band203Part09
import RiseSource.Band203Part10
import RiseSource.Band203Part11
import RiseSource.Band203Part12
import RiseSource.Band203Part13

namespace Collatz.FourRise.Slice.Size203

theorem grid : Span (Line table 203 223 206 8 202 layers) 2 202 := by
  have h := band2
  have h := h.append band11
  have h := h.append band24
  have h := h.append band37
  have h := h.append band47
  have h := h.append band57
  have h := h.append band66
  have h := h.append band75
  have h := h.append band84
  have h := h.append band94
  have h := h.append band105
  have h := h.append band117
  have h := h.append band132
  have h := h.append band151
  exact h

end Collatz.FourRise.Slice.Size203
