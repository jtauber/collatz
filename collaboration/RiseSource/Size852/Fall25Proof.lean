import RiseSource.Size852.Fall9Proof
import RiseSource.Size852.Fall25Keys1
import RiseSource.Size852.Fall25Keys2
import RiseSource.Size852.Fall25Keys3
import RiseSource.Size852.Fall25Keys4
import RiseSource.Size852.Fall25Keys5
import RiseSource.Size852.Fall25Keys6
import RiseSource.Size852.Fall25Keys7
import RiseSource.Size852.Fall25Keys8
import RiseSource.Size852.Fall25Part001
import RiseSource.Size852.Fall25Part002
import RiseSource.Size852.Fall25Part003
import RiseSource.Size852.Fall25Part004
import RiseSource.Size852.Fall25Part005
import RiseSource.Size852.Fall25Part006
import RiseSource.Size852.Fall25Part007
import RiseSource.Size852.Fall25Part008
import RiseSource.Size852.Fall25Part009
import RiseSource.Size852.Fall25Part010
import RiseSource.Size852.Fall25Part011
import RiseSource.Size852.Fall25Part012
import RiseSource.Size852.Fall25Part013
import RiseSource.Size852.Fall25Part014
import RiseSource.Size852.Fall25Part015
import RiseSource.Size852.Fall25Part016
import RiseSource.Size852.Fall25Part017
import RiseSource.Size852.Fall25Part018
import RiseSource.Size852.Fall25Part019
import RiseSource.Size852.Fall25Part020
import RiseSource.Size852.Fall25Part021
import RiseSource.Size852.Fall25Part022
import RiseSource.Size852.Fall25Part023
import RiseSource.Size852.Fall25Part024
import RiseSource.Size852.Fall25Part025

namespace Collatz.FourRise.Dyadic.Run852.Fall25
open Collatz.FourRise.Dyadic.Run852 Collatz.FourRise.PureKernel Collatz.FourRise.PureBridge

set_option maxHeartbeats 0
set_option maxRecDepth 120000
set_option exponentiation.threshold 2000
set_option Elab.async false

theorem directory :
    PureDone (pureCodeChunk pt 1733 863 838 22 3 32) 0 (codeChunkVol 863 32) :=
  (((dir1.append dir2).append (dir3.append dir4)).append ((dir5.append dir6).append (dir7.append dir8)))

theorem coverage :
    PureDone (pureChunk pt 852 879 1733 881 25 58 18 11 22 3 13 16)
      0 (chunkVolMin 852 18 58 13 16) :=
  (((((part1.append part2).append (part3.append part4)).append ((part5.append part6).append (part7.append part8))).append (((part9.append part10).append (part11.append part12)).append ((part13.append part14).append (part15.append part16)))).append ((((part17.append part18).append (part19.append part20)).append ((part21.append part22).append (part23.append part24))).append part25))

theorem limits : Windows.Limits 852 881 25 18 11 :=
  ⟨by decide, by decide, by decide +kernel, by decide⟩

theorem checked : BandMin 13 852 879 1733 881 25 58 18 11 (top.get 1733) :=
  pureFinishMin (rfl : pt.dat.inv = top.inv) (by decide) (by decide) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide) directory coverage

end Collatz.FourRise.Dyadic.Run852.Fall25
