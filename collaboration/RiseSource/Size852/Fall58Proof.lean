import RiseSource.Size852.Fall25Proof
import RiseSource.Size852.Fall58Keys1
import RiseSource.Size852.Fall58Keys2
import RiseSource.Size852.Fall58Keys3
import RiseSource.Size852.Fall58Keys4
import RiseSource.Size852.Fall58Keys5
import RiseSource.Size852.Fall58Keys6
import RiseSource.Size852.Fall58Keys7
import RiseSource.Size852.Fall58Keys8
import RiseSource.Size852.Fall58Part001
import RiseSource.Size852.Fall58Part002
import RiseSource.Size852.Fall58Part003
import RiseSource.Size852.Fall58Part004
import RiseSource.Size852.Fall58Part005
import RiseSource.Size852.Fall58Part006
import RiseSource.Size852.Fall58Part007
import RiseSource.Size852.Fall58Part008
import RiseSource.Size852.Fall58Part009
import RiseSource.Size852.Fall58Part010
import RiseSource.Size852.Fall58Part011
import RiseSource.Size852.Fall58Part012
import RiseSource.Size852.Fall58Part013
import RiseSource.Size852.Fall58Part014
import RiseSource.Size852.Fall58Part015
import RiseSource.Size852.Fall58Part016
import RiseSource.Size852.Fall58Part017
import RiseSource.Size852.Fall58Part018
import RiseSource.Size852.Fall58Part019
import RiseSource.Size852.Fall58Part020
import RiseSource.Size852.Fall58Part021
import RiseSource.Size852.Fall58Part022
import RiseSource.Size852.Fall58Part023
import RiseSource.Size852.Fall58Part024
import RiseSource.Size852.Fall58Part025
import RiseSource.Size852.Fall58Part026
import RiseSource.Size852.Fall58Part027
import RiseSource.Size852.Fall58Part028
import RiseSource.Size852.Fall58Part029
import RiseSource.Size852.Fall58Part030
import RiseSource.Size852.Fall58Part031
import RiseSource.Size852.Fall58Part032
import RiseSource.Size852.Fall58Part033
import RiseSource.Size852.Fall58Part034
import RiseSource.Size852.Fall58Part035
import RiseSource.Size852.Fall58Part036
import RiseSource.Size852.Fall58Part037
import RiseSource.Size852.Fall58Part038
import RiseSource.Size852.Fall58Part039
import RiseSource.Size852.Fall58Part040
import RiseSource.Size852.Fall58Part041
import RiseSource.Size852.Fall58Part042

namespace Collatz.FourRise.Dyadic.Run852.Fall58
open Collatz.FourRise.Dyadic.Run852 Collatz.FourRise.PureKernel Collatz.FourRise.PureBridge

set_option maxHeartbeats 0
set_option maxRecDepth 120000
set_option exponentiation.threshold 2000
set_option Elab.async false

theorem directory :
    PureDone (pureCodeChunk pt 1733 844 817 22 5 32) 0 (codeChunkVol 844 32) :=
  (((dir1.append dir2).append (dir3.append dir4)).append ((dir5.append dir6).append (dir7.append dir8)))

theorem coverage :
    PureDone (pureChunk pt 852 879 1733 881 58 118 37 22 22 5 13 16)
      0 (chunkVolMin 852 37 118 13 16) :=
  ((((((part1.append part2).append (part3.append part4)).append ((part5.append part6).append (part7.append part8))).append (((part9.append part10).append (part11.append part12)).append ((part13.append part14).append (part15.append part16)))).append ((((part17.append part18).append (part19.append part20)).append ((part21.append part22).append (part23.append part24))).append (((part25.append part26).append (part27.append part28)).append ((part29.append part30).append (part31.append part32))))).append ((((part33.append part34).append (part35.append part36)).append ((part37.append part38).append (part39.append part40))).append (part41.append part42)))

theorem limits : Windows.Limits 852 881 58 37 22 :=
  ⟨by decide, by decide, by decide +kernel, by decide⟩

theorem checked : BandMin 13 852 879 1733 881 58 118 37 22 (top.get 1733) :=
  pureFinishMin (rfl : pt.dat.inv = top.inv) (by decide) (by decide) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide) directory coverage

end Collatz.FourRise.Dyadic.Run852.Fall58
