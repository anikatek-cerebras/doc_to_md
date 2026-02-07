# Heisenberg and Schrodenberg PRM

**Table 1: Change log**
| **Date** | **Name** | **Summary of change** |
| --- | --- | --- |
| 7/26/24 | Mike Morrison | Added alternate data task index to input queues |
| 7/28/24 | Mike Morrison | Added fmac48h instruction; Added fpcw2 bit for fmac48h format; added 4b to 8b  translation table description to FP control register section. Xmac8 deprecated. |
| 7/28/24 | Mike Morrison | Added PLOG instruction |
| 7/28/24 | Mike Morrison | Added sztd1664 and zxtd1664 instructions |
| 7/29/24 | Mike Morrison | Added message passing section; added no-ctrl-task bit to input queue registers. |
| 8/1/24 | Mike Morrison | Rev’d doc to 0.3 |
| 8/1/24 | Mike Morrison | Added fdp48 instructions, updated opcode tables |
| 8/6/24 | Mike Morrison | Added section on main mem expansion to 60Kb and stack fault config changes. |
| 8/9/24 | Mike Morrison | Reorganized some bits in the extended DMA descriptor |
| 8/10/24 | Mike Morrison | Added activate/unblock thread bits to fabric in DSRs and FIFO DSRs. |
| 8/10/24 | Mike Morrison | Added end-of-dim-1 self block, task/thread unblock/activate to 4-D fabric out. |
| 8/10/24 | Mike Morrison | Reorganized DMA descriptor some more, moving some TX bits to extended descriptor.  Added ability to activate/unblock a different thread at end-of-dim-1 than at end-of-vector. |
| 8/11/24 | Mike Morrison | Updated 32-bit dsr load instructions to cover all DSR formats. |
| 8/15/24 | Mike Morrison | Added FIFO push/pop optimization stall section. |
| 8/29/24 | Mike Morrison | Updated self-stall documentation and new register bits in fab misc config.  Updated message passing config documentation |
| 8/30/24 | Mike Morrison | Fixed XDMA descriptor, bits 42:40. |
| 9/6/24 | Mike Morrison | Updated 4-D FIFO description for special padding skip behavior.  Added section on DMA FIFOs and padding skip. |
| 9/20/24 | Bob Schultz | Added Fab Adder description |
| 10/15/24 | Mike Morrison | Added constraint on combination of vector predication and simd-256FIFOs |
| 10/22/24 | Mike Morrison | Rev’d document to 0.4 |
| 10/22/24 | Mike Morrison | Deprecate MERGEF instruction |
| 10/22/24 | Mike Morrison | Add transmit state machine section |
| 10/22/24 | Mike Morrison | Add MERGE8/PACK8 instruction |
| 10/22/24 | Mike Morrison | Add SENCD… and SMERGE… instructions |
| 10/22/24 | Mike Morrison | Updated output queue configuration registers and added control injection to output queue section. |
| 10/23/24 | Mike Morrison | Replicated 16/32 bit comparison instruction pages from Schrodinger PRM and modified them to reflect lack of special behavior for fabric destinations on Heisenberg. |
| 10/23/24 | Mike Morrison | Added section on dense to sparse conversion |
| 10/23/24 | Mike Morrison | Added sections to output queue to describe changes to queue empty status and to oqflush. |
| 10/28/24 | Mike Morrison | Updated immediate encoding information for PACK8, MERGE8, SENCD\*, SMERGE\*, added more details on fp8 immediate decode in section 4.1. |
| 10/30/24 | Mike Morrison | Added range filter mode to always discard the index word. |
| 10/30/24 | Mike Morrison | Added new teardown pending section 17.9. |
| 10/30/24 | Mike Morrison | Deleted task-29 disable register bit from switch config register 2 (equivalent now in new register described in teardown pending section.) |
| 11/1/24 | Mike Morrison | Updated/clarified immediate encodings for xlat4to8, fmac48h, and fdp48\* instructions |
| 11/4/24 | Mike Morrison | Added DMERGE32X1 AND DMERGE64X1 instructions.  Added information in the transmit state machine section on how to use them.  No functional changes to the transmit state machine, though. |
| 11/4/24 | Mike Morrison | Added disable-setting-of-teardown-in-progress configuration bit to fab\_switch\_cfg\_2. |
| 11/5/24 | Mike Morrison | Thread forward progress guaranteeds and priority changes.  Added Section 27 and updated misc\_cfg\_1 definition.   |
| 12/6/24 | Mike Morrison | Fix SIMD-control polarity definition.  Add 64-bit moves to SIMD-256b instruction table. |
| 12/6/24 | Mike Morrison | Added section 10.5.3 describing 64-bit destination output fabric vectors setting the ctrl bit. |
| 1/29/25 | Mike Morrison | Added section  – DMA thread arbitration and section 25.2 – main memory organization and arbitration.  Two new bits to misc cfg 2 added to control main memory DMA arbitration; section 11. |
| 2/1/25 | Mike Morrison | Added new function to PFCTL to flush writes. New self-modifying code requirements for HBG documented in section 29 |
| 2/1/25 | Mike Morrison | Added requirements for clean-up of old DMA threads before starting new ones.  Section . |
| 2/6/25 | Mike Morrison | Added Performance counter section 30 |
| 2/12/25 | Mike Morrison | Deprecated xp8 instructions, changed xp8 CW to FPCW 2 |
| 2/12/25 | Mike Morrison | Copied QAVAIL/QDEPTH/QEMPTY/QFULL instruction pages from Schrodinger PRM and added text related to DMA FIFOs. |
| 2/12/25 | Mike Morrison | Added sections  and  covering clean termination of infinite length DMAs. |
| 2/21/25 | Mike Morrison | Added instruction pages for LD16XTD and LD32XTD |
| 2/21/25 | Mike Morrison | Updated SIMD-256b table |
| 2/24/25 | Mike Morrison | Update number of dma threads to 4rx, 4tx |
| 2/28/25 | Mike Morrison | Separated out perf counter event for FMA kills and updated description for it. |
| 3/2/25 | Mike Morrison | Added Section 31 to describe FMAC power optimizations; some of the text here was relocated from Section 0; some is new.  Added capability to power optimize non-SIMD-32 operations; new bits in misc config to disable optimizations. |
| 3/3/25 | Mike Morrison | Update tpz16/tpz32 instructions for optimization of 2x6 and 6x2 corner sizes. |
| 3/3/25 | Mike Morrison | Update definition of R5 loaded at task start.  Section 16.3. |
| 3/10/25 | Mike Morrison | Deprecate slave mode input queues |
| 3/10/25 | Mike Morrison | Allow feedthrough mode to turn corners |
| 3/11/25 | Mike Morrison | Update SIMD-256b instruction table |
| 3/21/25 | Mike Morrison | Added DMA suspend register. |
| 6/7/25 | Mike Morrison | Added enhancements to CB4. New instructions LDCFG128, LDCFG64. Added section 4.5, 6.6.  Update FPCW-2. |
| 6/8/25 | Mike Morrison | Added padding skip DSRs with 2-word alignment |
| 6/9/25 | Mike Morrison | Updated FMAC48H to SIMD8, FDP48 to SIMD-8. |
| 6/30/25 | Mike Morrison | Schrodenberg changes.  Section  has a complete summary with pointers to other sections that changed. |
| 7/4/25 | Mike Morrison | Added additional changes for SBG – behavior of qdepth/qavail, config address width changes for SP, watchpoints. |
| 8/5/25 | Bob Schultz | Updates to fab\_adder for 4x fp16+fp16=fp16 mode |
| 8/25/25 | Bob Schultz | Added 4x max(fp16) mode to fab\_adder |
| 9/16/25 | Bob Schultz | Added Downcast result (fp16 and fp8) modes to fab\_adder |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |

# Introduction

The Heisenberg tile is based on the Schrodinger tile and is backwards compatible most respects.  Any exceptions will be documented here.  Only features unique to Heisenberg are documented here.  For everything else, see the Schrodinger PRM.

The Schrodenberg tile is based on the Heisenberg tile, and any references to Heisenberg in this document should be assumed to also apply to Schrodenberg unless stated otherwise.

# SIMD-256b/SIMD-512b

The Heisenberg tile doubles the main datapath width from Schrodinger to 256 bits.  This allows a maximum of SIMD-16 for 16-bit operations or SIMD-8 for 32-bit instructions. There are a few special instructions that use a specialized datapath to run SIMD-32; refer to section 15 for more information about these.

The src0 and destination main datapath has been widened to 512 bits, allowing SIMD-16 operation of a handful of instructions with 32-bit src0/destination, including FMACHS, but with restrictions on src0 and destination being in the dcache.  (Again, a limited set of these instructions can also run SIMD-32.)

Instructions which can take advantage of SIMD-256 operations are summarized below.  Those marked with a “\*” in the SIMD-WIDTH column are also SIMD-512 capable..

**Table 2 SIMD-256b instructions**
| **Instruction** | **Schrodinger SIMD-width** | **Heisenberg SIMD width** | **Instruction** | **Schrodinger SIMD-width** | **Heisenberg SIMD width** |
| --- | --- | --- | --- | --- | --- |
| FADDE | SIMD-4 | SIMD-8 |  |  |  |
| FADDH | SIMD-8 | SIMD-16 |  |  |  |
| FADDHS | SIMD-4 | SIMD-16\* |  |  |  |
| FADDS | SIMD-4 | SIMD-8 |  |  |  |
| FADDSH | SIMD-4 | SIMD-16\* |  |  |  |
| FADDSSH | N/A | SIMD-8 |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |
|  |  |  |  |  |  |

There are also a number of restrictions on the operand types that can take advantage of the wider SIMD-256b datapath.  In particular:

- Vector predication is not allowed.
- All memory operands must be aligned on a 16-word boundary.
- GPRs (source only), immediate, 1-D and multi-D type DSR references are allowed as operands.  Standard FIFOs and circular buffers cannot be used SIMD-256b, but new SIMD-256 FIFO/circular buffer types are introduced that can. Fabric vectors or other miscellaneous operand types cannot execute SIMD-256b.
- 1-D memory operands must be stride 1.
- Multi-D operands must have stride 1 for dimension 1, and this must be configured by setting the XDSR’s S bit to zero; setting S=1 and the XDSR’s stride field will not enable SIMD-256b.  If, when advancing through higher-order dimensions, the address becomes unaligned to a 16-word boundary, the instruction will fall back to maximum SIMD-128 execution. SIMD-width is determined cycle-by-cycle, so if the operands realign, or start out misaligned but later align, the SIMD width may change.
- Address-as-operand mode DSRs cannot execute SIMD-256b.
- For FMACHS/FMSHS, src0 and src2 swap is not allowed.  Swapping src0/src2 will limit SIMD width to SIMD-4.
- The above requirements (except no vector predication) do not apply to 16-bit operands which are part of a mixed 16/32-bit **SIMD-8** instruction; however, the 16-bit operands must meet requirements for SIMD-8 operation in order for the instruction to execute SIMD-256b.  Note that for the instructions that support SIMD-512b, the requirements listed above must still be met for 16-bit operands in order to execute more than SIMD-8.
- The above requirements do not apply to dot product destination operands.  See the dot product instruction pages for a full definition of restrictions on dot product destination.

There are a few operations (marked with a \* in the table above) which have 32-bit operands but can execute SIMD-16 (i.e. SIMD-512b).  In order to execute SIMD-512b, 32-bit operands must be aligned on a 32-word boundary in dcache, or must be GPR or immediate. 

# Datapath latency changes.

## Two-cycle bypass under limited conditions

In Schrodinger, all floating-point operations and all memory destinations for any instruction type have a 3-cycle latency before the result can be reused.  Heisenberg introduces a 2-cycle latency under some conditions.  This is primarily intended to allow faster reuse of accumulator operands but can be used in many other cases.  There are a number of criteria that have to be met:

- Only the source 0 operand (**after **any src0/src1 swap) of 2src and 3src opcodes is eligible for the 2-cycle bypass.
- Instructions with src0/src2 operand swapping are not eligible.
- The destination operand must be generated on the same datapath as the source operand which is consuming it.  This means that if executing SIMD-8, for example, two-cycle bypass requires that if bypassing from the operation on datapath 6, the consumer must also be on datapath 6.  In general, this criterion can be met if the DSRs (or GPRs in case of scalar operations) for the destination and source are the same.
- Instructions which execute on the integer datapath can bypass to any instruction type.
- Instructions which execute on the floating point datapath can only bypass to other instructions which execute on the floating point datapath and have the same operand type.  Not all instructions which execute on the floating point datapath are capable of 2-cycle bypass.  The table below summarizes eligibility.

Note that the definition of which datapath is used is different for FP datapath instructions and integer datapath instructions.  For FP datapath instructions, datapath assignment is not dependent on operand width.  For integer datapath instructions, if an instruction has any 32-bit operand, it occupies two datapath slots.  For example a SIMD-4 FMACS will occupy FP datapaths 0, 1, 2, and 3, as will a SIMD-4 FMACH.  A SIMD-4 integer ADD32 will occupy datapaths (0/1, 2/3, 4/5, and 6/7); a SIMD-4 ADD16 will occupy datapaths 0, 1, 2, and 3.)

**Table 3 – FP datapath instruction 2-cycle bypass eligibility**
| **FP Instruction** | **2-cycle ****Bypass FROM type** | **2-cycle ****Bypass TO type** |
| --- | --- | --- |
| FMACH | FP16 | FP16 |
| FMACS | FP32 | FP32 |
| FMACE | FP32 | N/A |
| FMACHS | FP32 | FP32 |
| FMACES | FP32 | FP32 |
| FMSES | FP32 | FP32 |
| FMACSH | FP32 | FP16 |
| FMSH | FP16 | FP16 |
| FMSS | FP32 | FP32 |
| FMSE | FP32 | N/A |
| FMSHS | FP32 | FP32 |
| FMAC48H | FP16 PAIR | FP16 PAIR |
| FMAC8H\_\* | FP16 PAIR | FP16 PAIR |
| FMACSH | FP32 | FP16 |
| FMACHHE | FP16 | FP32 |
| FDIVSH | N/A | N/A |
| FDIVSS | N/A | N/A |
| FCPXSH | N/A | N/A |
| FCPXSS | N/A | N/A |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |

## Increased bypass penalty when using SIMD-256b/SIMD-512 in some cases

The upper 128 bits of datapath elements used for SIMD-256b instructions (upper 384 bits for SIMd-512b) do not participate in the full crossbar of bypasses that the lower 128 bits do.  The execution latency increases to 4 cycles in the following situations:

- If data is required in the upper 128 (or 384) bits of the datapath, and that data is coming from any datapath other than the one consuming it, there will be a 4-cycle latency.
- If data is required in the lower 128 bits of the datapath, and that data is coming from the upper 128 (or 384) bits, there will be a 4-cycle latency.
- If executing SIMD-32, if data is required on the wart datapath which is coming from anywhere other than the same instruction datapath which consumes the data, there will be a 4-cycle latency.
- If data is required on the main datapath which comes from the wart execution units, there will be a 4-cycle latency.

# Data formats

## 8-bit floating-point

Heisenberg supports two 8-bit floating point formats, one (FP8E5) with a 5-bit exponent and 2-bit mantissa, the other (FP8E4) with a 4-bit exponent and 3-bit mantissa.  Which format is used is determined by the instruction opcode.

Since the architecture is not byte-addressable, FP-8 values are either stored as pairs in a 16-bit word, or only the lower 8-bits of a 16-bit word is used, depending on the instruction.

When an immediate operand is used as an FP-8 source, the meaning is the same as for FP-16 operations.  In the case of 9-bit immediates, there may be more mantissa bits than are representable in the format.  The least significant bits of the immediate mantissa will be dropped if they do not fit in the format.  In the case of FP8E4, there is no encoding for infinity, and the 4-bit values normally used to encode infinities instead are interpreted as +/- 1.0\*2^8

For instructions where the operand is a pair of FP-8, the same immediate is replicated on both members of the pair.  Some 2src instructions which have an FP8 immediate operand specify the FP8 format as part of the opcode.  In these cases, the hardware can always perform the correct mapping from the 4-bit source to the 8-bit source.  Other instructions do not specify the format as part of the opcode (because the instruction behavior does not change based on format).  In these cases, the hardware always performs the 4-bit to 8-bit translation as if it were an FP8E5 format.  This means that if the intention was to use FP8E4 the values will not be as expected, except for +/- 0.0 and +/-2.0.  The FP8 immediate value when encoded for FP8E5, but intended for final use as an FP8E4 is shown in the table below.

<table>
  <thead>
    <tr>
      <th><strong>Encoding</strong></th>
      <th><strong>Nominal Value</strong></th>
      <th><strong>FP8E4 value when </strong><strong>type cannot be specified in opcode</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>0</td>
      <td>+1.0</td>
      <td>+1.5</td>
    </tr>
    <tr>
      <td>1</td>
      <td>+2.0</td>
      <td>+2.0</td>
    </tr>
    <tr>
      <td>2</td>
      <td>+4.0</td>
      <td>+2.5</td>
    </tr>
    <tr>
      <td>3</td>
      <td>+inf (FP8E5) <br>1.0*2^8(FP8E4)</td>
      <td>+1.5 * 2^8</td>
    </tr>
    <tr>
      <td>4</td>
      <td>+0.0</td>
      <td>+0.0</td>
    </tr>
    <tr>
      <td>5</td>
      <td>+0.125</td>
      <td>+0.5</td>
    </tr>
    <tr>
      <td>6</td>
      <td>+0.25</td>
      <td>+0.75</td>
    </tr>
    <tr>
      <td>7</td>
      <td>+0.5</td>
      <td>+1.0</td>
    </tr>
    <tr>
      <td>8</td>
      <td>-1.0</td>
      <td>-1.5</td>
    </tr>
    <tr>
      <td>9</td>
      <td>-2.0</td>
      <td>-2.0</td>
    </tr>
    <tr>
      <td>10</td>
      <td>-4.0</td>
      <td>-2.5</td>
    </tr>
    <tr>
      <td>11</td>
      <td>-inf (FP8E5)<br>1.0*2^8(FP8E4)</td>
      <td>-1.5 * 2^8</td>
    </tr>
    <tr>
      <td>12</td>
      <td>-0.0</td>
      <td>-0.0</td>
    </tr>
    <tr>
      <td>13</td>
      <td>-0.125</td>
      <td>-0.5</td>
    </tr>
    <tr>
      <td>14</td>
      <td>-0.25</td>
      <td>-0.75</td>
    </tr>
    <tr>
      <td>15</td>
      <td>-0.5</td>
      <td>-1.0</td>
    </tr>
  </tbody>
</table>

The FP8E4 format is shown below.  

| Sign:1 | Exponent:4 | Mantissa:3 |
| --- | --- | --- |

The encodings of this format follow industry standards which are not quite the same as would be presumed from extrapolating the IEEE standard to 8 bits.

- There is no representation of infinity.  When converting from FP16 to FP8, infinities are converted to +/- max normal.
- Quiet NaNs are represented by all 1’s in the exponent and all 1’s in the mantissa.  Sign can be one or zero.
- There is no signaling NaN encoding.
- Other than NaNs, an all-1’s exponent is considered a normal number.  The maximum magnitude normal number is 0b1111 in the exponent and 0b110 in the mantissa.
- Zeros and denormals follow the IEEE conventions.

The FP8E5 format is shown below.

| Sign:1 | Exponent:5 | Mantissa:2 |
| --- | --- | --- |

Encoding follows IEEE conventions.

Instructions using FP8 do not support destination-denormal-flush-to-zero.

## Double precision floating point

Heisenberg introduces the double-precision floating point data type which follows the IEEE standard.

When a double-precision operand is an immediate, the encoding is the same as for FP-16 operations, but is expanded to double precision.

## 64-bit integer

Heisenberg introduces support for 64-bit integers.  

## XP8 deprecated

On Heisenberg, fixed-point 8-bit instructions and data formats have been deprecated

## CB-4

Heisenberg introduces a 4-bit encoding for floating point numbers.  This is limited to the src1 operand of the XLAT4TO8, FMAC48H, and FDP48 instructions.  In terms of instruction semantics, it is always four 4-bit values packed into a 16-bit operand.  The instructions that use it always do operations in multiples of 4; if the instruction operates SIMD-1, consuming a single 16-bit src1 operand,it is actually effectively operating SIMD-4.

The 4-bit values do not have any hardware encodings which map them to floating point values.  Instead, a pair of translation tables are used.  Each translation table is a 16-entry lookup table which translates each possible 4-bit value to an 8-bit value.  The FMAC48H and FDP48 instructions determine whether to interpret the value as FP8E4 or FP8E5 based on a bit in the FPCW-2 configuration register (See section 8.1).

The two translation tables, referred to as “codebooks”, can be read and written through memory-mapped configuration-space.  The LDCFG128 instruction can also be used to write a full codebook in a single instruction. The memory-mapped format is shown in the table below.

**Table 4: Codebook table configuration register layout**
| **Register number** | **Bits 7:0** | **Bits 15:8** |
| --- | --- | --- |
| 0 | Table entry 0 | Table entry 1 |
| 1 | Table entry 2 | Table entry 3 |
| 2 | Table entry 4 | Table entry 5 |
| 3 | Table entry 6 | Table entry 7 |
| 4 | Table entry 8 | Table entry 9 |
| 5 | Table entry 10 | Table entry 11 |
| 6	 | Table entry 12 | Table entry 13 |
| 7 | Table entry 14 | Table entry 15 |

Codebook selection is controlled by a separate 64-bit “codebook-select” configuration register.  This register can be written through memory-mapped reads and writes, or can be loaded in a single cycle with a LDCFG64 instruction.  When any part of the codebook-select register is written, a 6-bit codebook-select-index is reset to zero.  This index register chooses which bit of the codebook-select register is used to choose the codebook.  At every **cycle** where one of the 4-bit instructions is executed, the codebook-select-index can be incremented.  The rate at which the index increments is controlled by the codebook-update-rate field of FPCW-2. (See section 8.1), and can be once every 1, 2, 3, or 4 execution cycles

Note that updates are based on cycle boundaries and **not** instruction boundaries.  This means that the pointer can advance multiple times while executing a single instruction.  It also means that software must carefully control instruction operands so that SIMD-width is well-known.

Once the index reaches 63, it will wrap around back to zero.  At this point, it is up to software to reload the codebook-select register with a new value.  The mechanism software uses to know when an update is needed is not defined by the architecture.  Possible mechanisms include rotating tasks, task customization, or periodic injection of control tasks.

There is a requirement of one “safe” instruction between a LDCFG128 instruction and any 4-bit instruction.  There is no such requirement for LDCFG64, so the most efficient instruction sequence is to first load the codebooks then load the codebook select register.  A 4-bit instruction can immediately follow a LDCFG64.

If using memory-mapped configuration writes to update the codebook or the codebook-select register, there must be at least 2 safe instructions between the configuration write and any 4-bit instruction.

The state of the codebook-select-index and the counter used to determine when next to update can be read from configuration register space, but cannot be directly written.

**Table 4: codebook select status register**
| 15:8 | Reserved |
| --- | --- |
| 6:2 | Codebook select index.  Reset to zero when any part of the codebook-select register is written to.  Incremented when 4-bit instructions are executed and the codebook update counter (bits 1:0 below) is equal to the codebook-select-update-rate defined in FPCW-2. |
| 1:0 | Codebook update counter.  Reset to zero when any part of the codebook-select register is written to.  Each cycle a 4-bit instruction is executed, this counter is incremented unless it is equal to the codebook-select-update-rate defined in FPCW-2, in which case it is reset to zero. |

# Register file widening

In order to accommodate double precision floating point, the general-purpose register file and its usage model has been modified.  All 16 registers are now 64 bits.  In prior architectures, 32-bit GPRs were constructed from a pair of 16-bit GPRs.  This register pairing is **removed** in Heisenberg and is the largest source of backwards compatibility issues with prior generations.  The register file looks like this:

**Table 5: General Purpose Register File**
| Bits 63:32 |
| --- |
| R0 |
| R1 |
| R2 |
| R3 |
| R4 |
| R5 |
| R6 |
| R7 |
| R8 |
| R9 |
| R10 |
| R11 |
| R12 |
| R13 |
| R14 |
| R15 |

The semantics of the register file are as follows:

- Any instruction with a 16-bit destination which writes to a 64-bit register will set the upper 48 bits to zero.
- Any instruction with a 32-bit destination which writes to a 64-bit register will set the upper 32 bits to zero.
- Any 16-bit operand which reads from a 64-bit register ignores the upper 48 bits.
- Any 32-bit operand which reads from a 64-bit register ignores the upper 32 bits.

# 64-bit128-bit support

Heisenberg adds support for double-precision floating point and 64-bit integer data types. The LDCFG128 instruction uses anew 128-bit integer datatype.

## Double precision floating point

Double precision floating support has been added.  Arithmetic is IEEE compliant **except **that double-precision denormal operands are not supported by the following arithmetic instructions:

- FMACD
- FMSD
- FADDD
- FSUBD
- FMULD
- FSQRD
- FDIVSD
- FCPXSD
- FSCALED
- FNORMD
- FD2S
- FD2XP32
- FD2XP64
- FRINTD

When any of the above instructions encounter a 64-bit denormal operand, the operand is converted to a same-signed zero.  A new “double-precision denormal operand” bit has been added to the Processor status word.  This bit will be set.  A corresponding bit in the exception mask register allows this to be treated as a floating-point exception.

The following arithmetic instructions always flush post-round denormal results to zero or minimum normal:

- FMACD
- FMSD
- FADDD
- FSUBD
- FMULD
- FSQRD
- FDIVSD
- FCPXSD
- FSCALED
- FNORMD
- FS2D

If any of the above instructions were to produce a result which would be denormal after rounding, the result is always flushed to either zero or minimum normal, depending on the rounding mode.  In this case, the IEEE underflow exception bit in the PSR is set.  As with any underflow, it can be unmasked in the exception mask register and treated as an exception.

Note that double precision load/store/move, compares, min/max, and sign-manipulation instructions do **not** flush denormal operands or results to zero.

There is full support for 32-bit denormals on the FS2D and FD2S instructions.  In the case of FD2S, the control-word’s flush-to-zero flag is ignored.

Arithmetic floating-point instructions are limited to SIMD-1.  Min, max, compare, and sign manipulation instructions can run SIMD-2.  Floating point moves can execute SIMD-4 if they meet the requirements of SIMD-256b operation.

### 64-bit dot product

Heisenberg does not have a native 64-bit dot product or sum-of-squares instruction.  A low-performance dot product can be synthesized with an FMAC instruction:

```text
mov64 r0 = 0
fmacd r0 = r0, [s0dsr], [s1dsr]
```

This will execute the dot product at a rate of one operation every 3 cycles, limited by the latency of the datapath.

For long vectors, a more performant version can be synthesized using a single-step loop which will execute at a rate of one operation per cycle, disregarding the overhead of the initialization and final sum instructions:

```text
mov64 r2 = 0 // initialize accumulator 2
ld16rp r0 = r2 // initialize accumulator 0 and 1 (copies 0 from r2)
setjt jt0 = dp_done // single-step jump target for loop completion
dp_loop:
	fmacd r0 = r0, [s0dsr], [s1dsr] // DSRs should be in single-step mode
	fmacd r1 = r1, [s0dsr], [s1dsr]
	fmacd r2 = r2, [s0dsr], [s1dsr]
	jmp dp_loop // This jmp will not normally consume an execution cycle.
dp_done:
	faddd r0 = r0, r1 // final sum, part 1
	faddd r0 = r0, r2 // final sum

```

Unfortunately, there is no option for a high-performance dot-product using microthreads.

There is also not a high-performance option for sum-of-squares.  The above structures can be used by replicating the operand on src0 and src1, but that incurs a performance penalty because the source operand must be read from memory twice which will always cause a bank conflict.

## 64-bit integer support.

64-bit integer instructions for data movement, add, subtract, logical operations, and compare have been added.  64-bit shifts, multiply, and divide have been omitted.

Most 64-bit integer operations can execute SIMD-2.  64-bit integer moves can execute SIMD-4 if they meet the requirements of SIMD-256b operation.

## 64-bit addressing

On prior architectures, 64-bit addressing was limited to load/store DSRs and XDSRs.  Though Schrodinger added support for addressing types other than an immediate address, these other addressing types are seldom used.  There are some changes and enhancements to 64-bit addressing, most of which are performance enhancements, but one of which is not 100% backwards compatible.  For ease of reference, all important aspects of 64-bit addressing are summarized below

**Table 6: 64-bit addressing features**
<table>
  <thead>
    <tr>
      <th>Feature</th>
      <th>Schrodinger</th>
      <th>Heisenberg</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Alignment requirement</td>
      <td>32-bit, except for [r6]/[r7], which requires 64-bit alignment.  <br>When using FIFOs or circular buffers, there may not be a wraparound in the middle of the operand.</td>
      <td>Same as Schrodinger</td>
    </tr>
    <tr>
      <td>R4 index scaling</td>
      <td>R4 scaled by a factor of 2 when index scaling is enabled.</td>
      <td>R4 is scaled by a factor of 4 when index scaling is enabled.</td>
    </tr>
    <tr>
      <td>64-bit memory DSR using fabric index</td>
      <td>Fabric index not allowed for 64-bit operands</td>
      <td>Fabric index is scaled by a factor of 4 if index scaling is enabled</td>
    </tr>
    <tr>
      <td>64-bit address-as-operand mode</td>
      <td>SIMD-1 maximum</td>
      <td>SIMD-2 maximum</td>
    </tr>
    <tr>
      <td>64-bit fabric source in fabric index mode</td>
      <td>Not supported</td>
      <td>Fabric index mode defined.  Maximum SIMD-1</td>
    </tr>
    <tr>
      <td>fabric data-as-address for 64-bit operand</td>
      <td>Not supported</td>
      <td>Supported.  Maximum SIMD-1.  </td>
    </tr>
    <tr>
      <td>Clear-source where source being cleared is 64-bits</td>
      <td>Not supported</td>
      <td>Not supported.</td>
    </tr>
  </tbody>
</table>

If any operand is 64-bit, instruction SIMD width is limited to SIMD-1 if any other operand is in fabric data-as-address mode or fabric index mode.

## 64-bit wavelet-triggered tasks

The way that SPRs are loaded for various wavelet-triggered task types has been updated to reflect the new register file organization.  See Section 16 for details.  16-bit 4x dense WTT format can be used for 64-bit dense data.  R0 will hold the 64-bit operand on task start.  A dedicated 64-bit sparse format has also been added.  R0 will hold the 64-bit operand and R4 the index.

## 64-bit fabric index mode

As indicated above, a 64-bit fabric index mode operand is supported. This uses the same fabric format as the 64-bit sparse wavelet triggered task.  The first word is the index; the following four words are the 64-bit data.  Instructions using this feature are limited to SIMD-1.

## 128-bit operands

128-bit source operands may not be GPR, LFSR or fabric vectors.

The table below summarizes support for various addressing features when using 128-bit operands.

<table>
  <thead>
    <tr>
      <th>Feature</th>
      <th>Heisenberg</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Alignment requirement</td>
      <td>32-bit, except for [r6]/[r7], which requires 128-bit alignment.<br>When using FIFOs or circular buffers, there may not be a wraparound in the middle of the operand.</td>
    </tr>
    <tr>
      <td>R4 index scaling</td>
      <td>R4 is scaled by a factor of 8 when index scaling is enabled.</td>
    </tr>
    <tr>
      <td>128-bit memory DSR using fabric index</td>
      <td>Not supported.</td>
    </tr>
    <tr>
      <td>128-bit address-as-operand mode</td>
      <td>Not supported.</td>
    </tr>
    <tr>
      <td>128-bit fabric source in fabric index mode</td>
      <td>Not supported.</td>
    </tr>
    <tr>
      <td>fabric data-as-address for 128-bit operand</td>
      <td>Supported</td>
    </tr>
    <tr>
      <td>Clear-source where source being cleared is 128-bits</td>
      <td>Not supported.</td>
    </tr>
    <tr>
      <td>Stack pop of 128-bit operand </td>
      <td>SP adjusted by +8 for [SP++], and +9 for [SP+++]</td>
    </tr>
  </tbody>
</table>

256

|  |  |
| --- | --- |
|  | , |
|  |  |
|  |  |
|  |  |
|  |  |
|  |  |
|  |  |
|  |  |

# Floating point defeaturing

The following features are removed on Heisenberg:

- Zero-exponent is normal (previously available for FP16 E5 and E6).
- Max-exponent is normal (previously available for FP16 E5 and E6)
- Stochastic rounding.  If stochastic rounding is selected, nearest-or-even will be used instead.  LFSRs will not be updated on execution of floating-point instructions if stochastic rounding is selected.
- Nan value propagation.  This is an optional IEEE feature which attempts to preserve the sign/mantissa of NaN operands when creating a NaN result.  Heisenberg will always return a default QNaN operation when the result of an operation is a NaN.  The default QNaN has sign 0, mantissa is all 0’s except for the msb.

# FP Control Registers

## Changes to existing registers

There are several changes to the floating-point control registers.  Several configuration bits have been defeatured.  The following registers have been replicated from the Schrodinger PRM.  Removed bits have strikethroughs.  Anything new is marked with (New to Heisenberg).

**Table 8:  Floating point control word register format**
<table>
  <thead>
    <tr>
      <th>15</th>
      <th>QNaNs cause Invalid operation exception.  When enabled, instructions which would signal an invalid operation exception for SNaN operands will also signal invalid operation for QNaN operands.  Note that this does not apply to FCMP or FMIN/FMAX; the “FCMP quiet” bit, below, controls whether or not QNaNs cause an invalid operation for those instructions.</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>14</td>
      <td>FCMP quiet.  When set FP compare and fmin/fmax instructions with QNaN operands do not signal an invalid operation exception.  </td>
    </tr>
    <tr>
      <td>13:12</td>
      <td>Exponent size for FP16<br>00 = 5 bit<br>01 = 6 bit<br>10 = Undefined<br>11 = 8 bit</td>
    </tr>
    <tr>
      <td>11:6</td>
      <td>FP16E6 (CBFLOAT) bias.  This can be in the range from 24-62.  Default value 0x1f.  Note that the bias for FP16E5 now has a dedicated register and does not use this.</td>
    </tr>
    <tr>
      <td>5</td>
      <td>FP16 maximum exponent (31 or 63) is treated as a normal number.  When enabled, infinities and NaNs are not representable in the FP16 format.  Not supported in 8b exp mode.<br>Reserved.  Not implemented on Heisenberg.</td>
    </tr>
    <tr>
      <td>4</td>
      <td>FP16 exponent 0 is normal.  When enabled, subnormal numbers are not representable in the FP16 format.  All zeros in both the exponent and mantissa does, however represent 0.0.   Not supported in 8b exp mode.<br>Reserved.  Not implemented on Heisenberg.</td>
    </tr>
    <tr>
      <td>3</td>
      <td>Destination subnormal flush to zero.  If enabled and the destination of any floating-point operation is a subnormal, the result is flushed to zero.  On Heisenberg, when this is enabled, denormals are flushed to zero pre-round; on prior generations, the flush-to-zero is applied post-rounding.</td>
    </tr>
    <tr>
      <td>2:0</td>
      <td>Rounding mode:<br>000: IEEE round to nearest or even<br>001: IEEE round towards zero<br>010: IEEE round towards -infinity<br>011: IEEE round towards +infinity<br>100: Round to nearest or even, clip overflows to max. normal.<br>101: Undefined<br>110: Stochastic rounding.  {random[2:0], 1’b1} is added to the 4 bits below the least significant mantissa bit.  Same as nearest or even on Heisenberg.<br>111: Stochastic rounding, clip overflows to max. normal. Same as nearest or even on Heisenberg.</td>
    </tr>
  </tbody>
</table>

**Table 8: Fscale configuration register format**
<table>
  <thead>
    <tr>
      <th>15:8</th>
      <th>Reserved</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>7:6</td>
      <td>FSCALEH instruction source operand exponent size select<br>00 = 5 bit<br>01 = 6 bit<br>10 = Undefined<br>11 = 8 bit</td>
    </tr>
    <tr>
      <td>5:4</td>
      <td>FSCALEH instruction destination operand exponent size select<br>00 = 5 bit<br>01 = 6 bit<br>10 = Undefined<br>11 = 8 bit</td>
    </tr>
    <tr>
      <td>3</td>
      <td>FSCALEH instruction source: exponent 0 is normal.  Not supported for 8b exp sources. <br>Reserved.  Not implemented on Heisenberg.</td>
    </tr>
    <tr>
      <td>2</td>
      <td>FSCALEH instruction destination: exponent 0 is normal.  Not supported for 8b exp destinations. <br>Reserved.  Not implemented on Heisenberg.</td>
    </tr>
    <tr>
      <td>1</td>
      <td>FSCALEH instruction source max exponent is normal. Not supported for 8b exp sources.<br>Reserved.  Not implemented on Heisenberg.</td>
    </tr>
    <tr>
      <td>0</td>
      <td>FSCALEH instruction destination max exponent is normal. Not supported for 8b exp destinations.<br>Reserved.  Not implemented on Heisenberg.</td>
    </tr>
  </tbody>
</table>

**Table 8: FPCW-2 (formerly Fixed-point configuration) register format**
<table>
  <thead>
    <tr>
      <th>15:1</th>
      <th colspan="4">Reserved</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td></td>
      <td colspan="4"></td>
    </tr>
    <tr>
      <td>9:8</td>
      <td colspan="4">4-bit codebook update rate.<br>00 = every execution cycle<br>01 = every 2 execution cycles<br>10 = every 3 execution cycles<br>11 = every 4 execution cycles</td>
    </tr>
    <tr>
      <td>7</td>
      <td colspan="4">FP8 format to use when converting from 4 bit to 8-bit in the fmac48h and fdp48 instructions.<br>fp8e4m3 = 0<br>fp8e5m2 = 1</td>
    </tr>
    <tr>
      <td>6:2</td>
      <td colspan="4">FP16E5 (IEEE-standard FP16) bias.  This can be in the range from 1-30.  Default value 0xf.  Note that on previous architectures, the FP16E5 and FP16E6 bias register was shared.  Heisenberg introduces this register so that they are independently configurable.</td>
    </tr>
    <tr>
      <td>1:0</td>
      <td colspan="4">Fixed point format<br>00: 7 bits of fraction<br>01: 6 bits of fraction<br>10: 5 bits of fraction<br>Reserved (XP8 deprecated)</td>
    </tr>
    <tr>
      <td colspan="2">6</td>
      <td>Table entry 14</td>
      <td>Table entry 15</td>
    </tr>
  </tbody>
</table>

# Task Customization

Heisenberg features a task customizer which is intended to reduce the overhead of moving accumulators back and forth to the dcache and of local accumulator roll-up to a larger format.  When this mode is used, it becomes unnecessary to zero out the accumulators before use and moving final accumulator data to the outgoing buffer can be merged into the final accumulation.  The task rotator keeps track of the current state of the accumulators and will dispatch a different task depending on accumulator state and whether or not roll-up to a larger accumulator is needed.  In this mode, a control wavelet is interpreted as an end-of-data sentinel and further modifies the task selection whenever a data wavelet is followed by a control wavelet. Data wavelets followed by a control wavelet will cause the control wavelet to be **discarded**.  Only in the case where there are no preceding data wavelets will the control wavelet itself activate a task.  The task index of the control wavelet is used to select the task to execute, so it must be set appropriately by the sender.

The task customizer state machine determines which of up to 9 different tasks are activated.  “Data Task” is the normal task for the color.  The three msbs of the input queue’s alternate task ID are concatentated with the three-bit custom-task ID described below to choose which task to activate.  In the case of the “Data task”, the normal data task for the input queue is used if the input queue’s alternate-task ID is zero.  Otherwise, custom-task-0 is executed.

In the desription elow, Custom Tasks 0 through 7 are the same tasks executed as if a control wavelet-triggered task were started with a 6-bit task index defined by the concatenation of input queue’s alternate-task-id bits \[5:3\] and the 3-bit Custom task number.   For example, if the input queue’s alternate task ID is 0x18, custom-task-1 would execute the same task as a control wavelet-triggered task with index 0x19 (0b011 from input queue alternate id\[5:3\] concatenated with 0b001 (custom task 1).  When there are no data wavelets which are part of the sequence, the control wavelet task ID is used as the task index without any regards to alternate task IDs.  Note that if rollup accumulators are not being used, there are only 5 possible tasks instead of 9.

Figure  – Task customization state machine

State machine operation is as follows:

- Accumulator state 0 (local accumulator invalid, roll-up accumulator invalid, accum-count 0)
  - If a control wavelet is received with no data wavelets, the task associated with the control wavelet is executed which should be a special-case task for no valid weights/activations received (100% sparsity)
  - If a data wavelet followed by a control wavelet is received, execute task custom task 3.  This task should do a multiply operation, placing the data directly in the outgoing buffer.  Remain in state 0.
  - Otherwise, execute task custom task 1. This should perform a multiply operation, writing the result to the local accumulator.  Set accum-count to 1. Advance to state 1.
- Accumulator state 1 (local accumulator valid, roll-up accumulator invalid, not at max accumulation count):
  - If a data wavelet followed by a control wavelet is received, execute task custom task 2.  This task should do a MAC operation, placing the data directly in the outgoing buffer.  Goto state 0.
  - Otherwise, execute the normal data task (which may be custom task 0 if the input queue’s alternate data task ID is non-zero). This should perform a MAC operation, writing the result to the local accumulator. Increment accum-count. If incremented accum-count is at limit and roll-up is enabled, advance to state 2. Otherwise, and remain in state 1.
- Accumulator state 2 (local accumulator valid, roll-up accumulator invalid, at max accumulation count):
  - If a data wavelet followed by a control wavelet is received, execute task custom 2.  This task should do a MAC operation, placing the data directly in the outgoing buffer.  Goto state 0.
  - Otherwise, execute custom task 4. This should perform a MAC operation, writing the result to the roll-up accumulator. Reset accum-count to zero, Goto state 3.
- Accumulator state 3 (local accumulator invalid, roll-up accumulator valid, accum-count 0):
  - If a data wavelet followed by a control wavelet is received, execute task custom 6.  This task should do a MAC operation using the roll-up accumulator as source, placing the data directly in the outgoing buffer.  Goto state 0.
  - Otherwise, execute custom task 1. This should perform a multiply operation, writing the result to the local accumulator. Set accum-count to 1. Advance to state 4.
- Accumulator state 4 (local accumulator valid, roll-up accumulator valid, not at max accumulation count):
  - If a data wavelet followed by a control wavelet is received, execute custom task 7.  This task should do a MAC operation to the local accumulator followed by an ADD with the roll-up accumulator, placing the data directly in the outgoing buffer.  Goto state 0.
  - Otherwise, execute the normal data task (which may be custom task 0 if the input queue’s alternate data task ID is non-zero). This should perform a MAC operation, writing the result to the local accumulator. If received count is at limit and roll-up is enabled, advance to state 5. Otherwise, increment accum-count and remain in state 4.
- Accumulator state 5 (local accumulator valid, roll-up accumulator valid, at max accumulation count):
  - If a data wavelet followed by a control wavelet is received, execute task custom 7.  This task should do a MAC operation to the local accumulator followed by an ADD with the roll-up accumulator, placing the data directly in the outgoing buffer.  Goto state 0.
  - Otherwise, execute task custom 5.  This should perform a MAC operation, writing the result to the local accumulator followed by an ADD, writing the result to the roll-up accumulator.  Reset accum-count to zero. Goto state 3.

The following table summarizes the task requirements:

**Table 9—Task summary for task customizer**
<table>
  <thead>
    <tr>
      <th><strong>Task </strong><strong>ID</strong></th>
      <th><strong>Reason for activation</strong></th>
      <th><strong>Action</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Data task or Custom-0</td>
      <td>Non-final with local accumulator valid, no roll-up needed (states 1 and 4)</td>
      <td>MAC &lt;local_accum&gt; = &lt;local_accum&gt; + wgt * act</td>
    </tr>
    <tr>
      <td>index from wavelet</td>
      <td>Control wavelet without preceding data wavelet.  (state 0)</td>
      <td>MOV &lt;output_buffer&gt; = 0</td>
    </tr>
    <tr>
      <td>Custom-1</td>
      <td>Non-final with local accumulator invalid (states 0 and 3)</td>
      <td>MUL &lt;local_accum&gt; = wgt * act</td>
    </tr>
    <tr>
      <td>Custom -2</td>
      <td>Final with local accumulator valid, roll-up accumulator invalid (states 1, 2)</td>
      <td>MAC &lt;output buffer&gt; = &lt;local_accum&gt; + wgt * act</td>
    </tr>
    <tr>
      <td>Custom-3</td>
      <td>Final with both local and roll-up accumulator invalid (state 0)</td>
      <td>MUL &lt;output_buffer&gt; = wgt * act</td>
    </tr>
    <tr>
      <td>Custom-4</td>
      <td>Non-final with local accumulator valid, roll-up accumulator invalid, roll-up needed. (state 2)</td>
      <td>MAC &lt;rollup_accum&gt; = &lt;local_accum&gt; + wgt * act</td>
    </tr>
    <tr>
      <td>Custom-5</td>
      <td>Non-final with both local and roll-up accumulator valid, roll-up needed (state 5)</td>
      <td>MAC &lt;local_accum&gt; = &lt;local_accum&gt; + wgt * act<br>ADD &lt;rollup_accum&gt; = &lt;rollup_accum&gt; + &lt;local_accum&gt;</td>
    </tr>
    <tr>
      <td>Custom-6</td>
      <td>Final with local accumulator invalid, roll-up accumulator valid (state 3)</td>
      <td>MAC &lt;output bffer&gt; = &lt;rollup_accum&gt; + wgt * act</td>
    </tr>
    <tr>
      <td>Custom-7</td>
      <td>Final with both local and roll-up accumulator valid (states 4, 5)</td>
      <td>MAC &lt;local_accum&gt; = &lt;local_accum&gt; + wgt * act<br>ADD &lt;output_buffer&gt; = &lt;rollup_accum&gt; + &lt;local_accum&gt;</td>
    </tr>
  </tbody>
</table>

The table below summarizes the instructions which can be used in various situations. The FMACHHE and FMACSH instructions are new to Heisenberg.

**Table 9—Instruction summary for rotating tasks with 16-bit/32-bit source data**
<table>
  <thead>
    <tr>
      <th></th>
      <th>Source 16b<br>Local 16b<br>No roll-up<br>Final 16b</th>
      <th>Source 16b<br>Local 32b<br>No roll-up<br>Final 32b</th>
      <th>Source 16b<br>Local 16b<br>Rollup 32b<br>Final 32b</th>
      <th>Source 16b<br>Local 32b<br>No Rollup<br>Final 16</th>
      <th>Source 32b<br>Local 32b<br>No rollup<br>Final 32b</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Data task  (L = L + w*a)</td>
      <td>FMACH</td>
      <td>FMACHS</td>
      <td>FMACH</td>
      <td>FMACHS</td>
      <td>FMACS</td>
    </tr>
    <tr>
      <td>Custom-1 (L = w*a)</td>
      <td>FMACH (src0 0.0)</td>
      <td>FMACHS (src0 0.0)</td>
      <td>FMACH<br>(src0 0.0)</td>
      <td>FMACHS<br>(src0 0.0)</td>
      <td>FMULS</td>
    </tr>
    <tr>
      <td>Custom-2 (F = L +w*a)</td>
      <td>FMACH</td>
      <td>FMACHS</td>
      <td>FMACHHE*</td>
      <td>FMACSH*</td>
      <td>FMACS</td>
    </tr>
    <tr>
      <td>Custom-3 (F = w*a)</td>
      <td>FMULH</td>
      <td>FMACHS<br>(src0 0.0)</td>
      <td>FMACHS<br>(src0 0.0)</td>
      <td>FMACH<br>(src0 0.0)</td>
      <td>FMULS</td>
    </tr>
    <tr>
      <td>Custom-4 (R= L + w*a)</td>
      <td>N/A</td>
      <td>N/A</td>
      <td>FMACHHE*</td>
      <td>N/A</td>
      <td>N/A</td>
    </tr>
    <tr>
      <td>Custom-5 (L = L + w*a)<br>Custom-5 (R = L + R)</td>
      <td>N/A</td>
      <td>N/A</td>
      <td>FMACH<br>FADDHS</td>
      <td>N/A</td>
      <td>N/A</td>
    </tr>
    <tr>
      <td>Custom-6 (F = R + w*a)</td>
      <td>N/A</td>
      <td>N/A</td>
      <td>FMACHS</td>
      <td>N/A</td>
      <td>N/A</td>
    </tr>
    <tr>
      <td>Custom-7 (L = L + w*a)<br>Custom-7 (F = L + R)</td>
      <td>N/A</td>
      <td>N/A</td>
      <td>FMACH<br>FADDHS</td>
      <td>N/A</td>
      <td>N/A</td>
    </tr>
  </tbody>
</table>

The table below summarizes instructions which can be used for FP8 source operands.  Note that there are no instructions which mix FP8 and FP32, so if a 32-bit rollup accumulator is desired, extra instructions are needed each time there is a roll-up.

**Table 9 – Instruction summary for FP8 source data**
<table>
  <thead>
    <tr>
      <th></th>
      <th>Source FP8<br>Local 16b<br>No roll-up<br>Final 16b</th>
      <th>Source FP8<br>Local 16b<br>Rollup 32b<br>Final 32b</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Data task  (L = L + w*a)</td>
      <td>FMAC8H*</td>
      <td>FMAC8H*</td>
    </tr>
    <tr>
      <td>Custom-1 (L = w*a)</td>
      <td>FMAC8H*<br>(Src0 0.0)</td>
      <td>FMAC8H*<br>(Src0 0.0)</td>
    </tr>
    <tr>
      <td>Custom-2 (F = L +w*a)</td>
      <td>FMAC8H*</td>
      <td>FMAC8HS*<br>FH2S</td>
    </tr>
    <tr>
      <td>Custom-3 (F = w*a)</td>
      <td>FMAC8H*<br>(Src0 0.0)</td>
      <td>FMAC8H*<br>(Src0 0.0)<br>FH2S</td>
    </tr>
    <tr>
      <td>Custom-4 (R= L + w*a)</td>
      <td>N/A</td>
      <td>FMAC8H*<br>FH2S</td>
    </tr>
    <tr>
      <td>Custom-5 (L = L + w*a)<br>Custom-5 (R = R + L)</td>
      <td>N/A</td>
      <td>FMAC8H*<br>FADDHS</td>
    </tr>
    <tr>
      <td>Custom-6 (F = R + w*a)</td>
      <td>N/A</td>
      <td>FMAC8H*<br>(Src0 0 .0)<br>FADDHS</td>
    </tr>
    <tr>
      <td>Custom-7 (L = L + w*a)<br>Custom-7 (F = R + L)</td>
      <td>N/A</td>
      <td>FMAC8H*<br>FADDHS</td>
    </tr>
  </tbody>
</table>

In order to take advantage of the feature, the hardware needs to be able to look ahead and determine whether or not the next wavelet is a control wavelet.  Input queues must be configured to not start a task until there is one extra half-wavelet in the input queue beyond what is normally required. Additionally, the “control-wavelet-at-head-makes-task-ready” bit must be set in the input queue configuration register.  For, for example, for 16-bit sparse data, this means configuring the queue to require at least 3 half-wavelets before starting a task (two for the data+index, plus one more for the first half-wavelet of the next WTT.  This allows the hardware to look ahead and know whether or not the next wavelet is a control wavelet.  Failure to meet this requirement will result in undefined operation. When using variable-size WTT formats, the hardware ignores the num-half-wavelets-to-start-task configuration and automatically takes care of ensuring that there is at least one extra half-wavelet in the queue before allowing a task to proceed when in task customization mode.

Additionally, the new-to-Heisenberg “Enable Task Customization” bit must be set in Input queue configuration register 0.

No input queue may have Task Customization enabled in conjunction with no-pop mode.  It is also expected that no additional data will be popped from the queue during execution of the task; doing so would make it impossible to determine whether or not the next task is a control-task at the time of task start.

If rollup accumulation is desired, the task rotator counters are used to track accumulator counts.  Bit 14 of input queue configuration register 0 must be set, and bit 13 should be configured to select the appropriate task rotator.  If bit 14 is not set, rollup is disabled, and the maximum count is infinite. The accum-count referred to in the prior description comes from the task rotator and is configured in the same way as if baseline task rotation were being used. (Count runs from 0 to limit if limit is odd or 1 to limit+1 if limit is even). Note that the accum-counts referred to in the state machine description are the conceptual counts and the actual counts in the registers are off-by-one if the limit is even.

When used in conjunction with an input queue with task customization enabled, the task rotator function is modified to automatically reset the counter to zero (reset to 1 for even limit) at end-of-data.

When task customization is enabled and one of the Custom-1 through Custom-7 tasks is selected, the task ID will be placed in the task\_id field of R5.

Task customization is enabled in the Input queue configuration registers.  See Section 18.2

The state of the accumulators is tracked in a per-input queue register.  The format of this register is shown below.  When configuring task customization software should zero out the accumulator valid fields. If doing this with microcode, there must be at least 4 nops or other “safe” instructions between the instruction writing the register and end-of-task.

**Table 9 – Accumulator state register definition**
| 15:2 | Reserved  |
| --- | --- |
| 1 | Rollup accumulator valid |
| 0 | Local accumulator valid |

# DSR changes

## DSR/XDSR encoding changes

Changes from Schrodinger are marked in green. 

**10**
<table>
  <thead>
    <tr>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="2"></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td></td>
      <td colspan="3"></td>
      <td colspan="3"></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="5"></td>
      <td></td>
      <td></td>
      <td colspan="5"></td>
      <td colspan="16"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="2"></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td></td>
      <td colspan="3"></td>
      <td colspan="3"></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="5"></td>
      <td></td>
      <td></td>
      <td colspan="5"></td>
      <td colspan="16"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td></td>
      <td colspan="3"></td>
      <td colspan="3"></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="5"></td>
      <td colspan="16"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="3"></td>
      <td colspan="3"></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="5"></td>
      <td colspan="16"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="2"></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td colspan="9"></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td colspan="16"></td>
      <td colspan="16"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="2"></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="2"></td>
      <td colspan="2"></td>
      <td colspan="8"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td colspan="16"></td>
      <td colspan="16"></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td></td>
      <td colspan="3"></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td colspan="16"></td>
      <td colspan="16"></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td></td>
      <td colspan="3"></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td colspan="16"></td>
      <td colspan="16"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="2"></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td colspan="5"></td>
      <td colspan="2"></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td colspan="16"></td>
      <td colspan="16"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="2"></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="2"></td>
      <td colspan="7"></td>
      <td colspan="2"></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td colspan="16"></td>
      <td colspan="8"></td>
      <td colspan="8"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="2"></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="2"></td>
      <td colspan="7"></td>
      <td colspan="2"></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td colspan="16"></td>
      <td colspan="4"></td>
      <td colspan="12"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="2"></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="2"></td>
      <td colspan="7"></td>
      <td colspan="2"></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td colspan="16"></td>
      <td colspan="4"></td>
      <td colspan="12"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="2"></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="3"></td>
      <td colspan="5"></td>
      <td colspan="4"></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td colspan="16"></td>
      <td colspan="16"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
  </tbody>
</table>

**10**
<table>
  <thead>
    <tr>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <td colspan="62"></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="6"></td>
      <td colspan="6"></td>
      <td colspan="5"></td>
      <td colspan="5"></td>
      <td></td>
      <td></td>
      <td colspan="18"></td>
      <td></td>
      <td colspan="16"></td>
    </tr>
    <tr>
      <td colspan="62"></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="6"></td>
      <td colspan="6"></td>
      <td colspan="5"></td>
      <td colspan="5"></td>
      <td></td>
      <td></td>
      <td colspan="14"></td>
      <td colspan="2"></td>
      <td colspan="2"></td>
      <td></td>
      <td colspan="14"></td>
      <td colspan="2"></td>
    </tr>
    <tr>
      <td colspan="62"></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="3"></td>
      <td colspan="16"></td>
      <td colspan="4"></td>
      <td colspan="4"></td>
      <td colspan="4"></td>
      <td></td>
      <td colspan="5"></td>
      <td colspan="22"></td>
    </tr>
    <tr>
      <td colspan="62"></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="23"></td>
      <td></td>
      <td colspan="6"></td>
      <td colspan="3"></td>
      <td colspan="4"></td>
      <td colspan="8"></td>
      <td colspan="14"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
  </tbody>
</table>

<table>
  <thead>
    <tr>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="3"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td></td>
      <td colspan="3"></td>
      <td colspan="3"></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="5"></td>
      <td></td>
      <td></td>
      <td colspan="5"></td>
      <td colspan="16"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="3"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td></td>
      <td colspan="3"></td>
      <td colspan="3"></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="5"></td>
      <td></td>
      <td></td>
      <td colspan="5"></td>
      <td colspan="16"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td></td>
      <td colspan="3"></td>
      <td colspan="3"></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="5"></td>
      <td colspan="16"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="3"></td>
      <td colspan="3"></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="5"></td>
      <td colspan="16"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td colspan="9"></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td colspan="15"></td>
      <td colspan="16"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="2"></td>
      <td colspan="2"></td>
      <td colspan="8"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td colspan="15"></td>
      <td colspan="16"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td></td>
      <td colspan="3"></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td colspan="15"></td>
      <td colspan="16"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td></td>
      <td colspan="3"></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td colspan="15"></td>
      <td colspan="16"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td colspan="5"></td>
      <td colspan="2"></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td colspan="15"></td>
      <td colspan="16"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="2"></td>
      <td colspan="7"></td>
      <td colspan="2"></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td colspan="15"></td>
      <td colspan="8"></td>
      <td colspan="8"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="2"></td>
      <td colspan="7"></td>
      <td colspan="2"></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td colspan="15"></td>
      <td colspan="8"></td>
      <td colspan="8"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="2"></td>
      <td colspan="7"></td>
      <td colspan="2"></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="4"></td>
      <td></td>
      <td colspan="15"></td>
      <td colspan="8"></td>
      <td colspan="8"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="6"></td>
      <td colspan="8"></td>
      <td colspan="46"></td>
    </tr>
  </tbody>
</table>

<table>
  <thead>
    <tr>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <td colspan="62"></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="6"></td>
      <td colspan="6"></td>
      <td colspan="5"></td>
      <td colspan="5"></td>
      <td></td>
      <td colspan="19"></td>
      <td colspan="17"></td>
    </tr>
    <tr>
      <td colspan="62"></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="6"></td>
      <td colspan="6"></td>
      <td colspan="5"></td>
      <td colspan="5"></td>
      <td></td>
      <td colspan="15"></td>
      <td colspan="2"></td>
      <td colspan="2"></td>
      <td colspan="15"></td>
      <td colspan="2"></td>
    </tr>
    <tr>
      <td colspan="62"></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="3"></td>
      <td colspan="16"></td>
      <td colspan="4"></td>
      <td colspan="4"></td>
      <td colspan="4"></td>
      <td></td>
      <td colspan="5"></td>
      <td colspan="22"></td>
    </tr>
    <tr>
      <td colspan="62"></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="23"></td>
      <td></td>
      <td colspan="6"></td>
      <td colspan="3"></td>
      <td colspan="4"></td>
      <td colspan="8"></td>
      <td colspan="14"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
    <tr>
      <td colspan="9"></td>
      <td colspan="53"></td>
    </tr>
  </tbody>
</table>

## DSR length changes

The width of the length for fabric, 1-D, and circular buffer/FIFO DSRs has been increased from 15 to 16 bits.  The encoding for infinite length for these DSR formats changes from 0x7fff to 0xffff.

The 4-D DSR format functionality is unchanged.  However, bit 15 of the length has been moved to bit 15 of the DSR and bit 39 of the DSR, where length bit 15 previously resided, is reserved.

### Stride register changes

Stride registers have been widened from 15 bits to 16 bits.  This is to accommodate the wider DSR length format when stride registers are used for length recharge.

## DSR address changes

For Schrodenberg, DSR addresses have been extended 

On Schrodenberg, address calculation for all memory accesses except for instruction fetch uses 1-bit arithmetic.  When address calculation uses R4 as an index register, the lower 1 bits of R4 are used.  When R4 is loaded as part of a wavelet triggered task, it is zero extended, so the address range accessible when using R4 is from the base address to base\_address+64k for most WTT types.  Some WTT types do not encode bit 15 of the index and are limited to less.

## Input fabric vectors in data-as-address mode for destination

The Destination DSR may use an input fabric vector in data-as-address mode.  The data-as-address mode has been moved to bit 54 of the DSR.  Bit 54 is always zero for destination fabric vector DSRs.  Whenever a destination operand is a fabric-type DSR and bit 54 is set, it will be interpreted as a source fabric vector in data-as-address mode.  All features of source fabric vectors which can be used in data-as-address mode may be used by the destination operand.

Dest-same-as-src0 and Dest-same-as-src1 can be used for data-as-address fabric vectors.  With this exception, it is not allowed for destination data-as-address fabric vectors to be used when either the src0 or src1 operand is a fabric vector.

As with source fabric vectors in data-as-address mode, on Schrodenberg, the upper  bits for the address comes from the DSR.

## Output fabric vectors

### Sideband advance/reset

The local-switch-on-end feature has been replaced with sideband-advance-on-end.  The sideband-advance is similar to local switch but can be carried through the fabric. Except where noted otherwise, this bit has the same usage restrictions and caveats as local-switch-on-end does for Schrodinger. See Section 17.3 for more details.

A sideband-reset-on-end bit has also been added.  This is similar to sideband -advance.  Like sideband-advance, it has all the same usage restrictions and caveats that local-switch-on-end does for Schrodinger.  See Section 17.3 for details.

### Activate/unblock of threads.

The former “unblock thread” bit now applies to both activate and unblock and the thread being activated/unblocked can be a DMA thread or a microthread.  When set, the unblock/activate action takes place on a thread rather than a task.  “color” field 0-3 is for RX DMA threads, 8-11 is for TX dma threads, and 16-27 is for uthreads.  All others are undefined.  Activating a microthread has no meaning.

### Control bit for 64-bit destinations

If ctrl-always mode is used, a 64-bit destination will be sent as two 32-bit control wavelets.

If ctrl-at-end is used, the final 64-bit destination will be divided in half.  The first 32 bits sent as data and the second 32 bits sent as control.

imov64/fmov64 do not pass through control bits from fabric-in to fabric-out in the way that their 16- and 32-bit counterparts do.

Ctrl-xform should never be used with a 64-bit instruction.

## 4-D Fabric output DSRs

A new 4-D fabric output DSR format has been added which is mostly the same as the fabric output vector DSR format.  The major difference is that the length counter uses a multi-dimensional vector format similar to 4-D memory DSRs, but more limited in size. The purpose of this feature is to allow periodic insertions of sideband-advance and sideband reset controls which can be useful in certain applications.  The sideband-advance-on-end and sideband-reset-on-end bits are redefined to cause a sideband advance/reset each time dimension one of the length counts down to zero.   Two additional bits in the DSR enable sideband advance/reset to be sent when the dimension two length counts down to zero (at end of dim 2, these override the dim-1-sb-adv/rst bits, which, would also simultaneously count down to zero.).  For example a 4x5 vector with sb-adv on dim-1 and sb-rst on dim 2 could be used which would send 5 words + sb-adv, 5 words + sb-adv, 5 words +sb-adv, 5 words  + sb-rst.

Additionally, the DSR can be programmed to self-block at the end-of-dimension 1 and/or activate/unblock a task or thread at the end of dimension 1.  This feature can only be used when in microthread mode, and only when the DSR is providing the overall vector length.  The activate/unblock action at the end of dimension 1 is encoded in the XDSR and is different from the the activate/unblock action at the normal end-of-vector.  The action at end-of-dimension 1 does **not **apply when the upper dimensions are also complete.    Unlike sb\_adv/sb\_rst, end-of-dimension-2 does **not necessarily **mean that end-of-dim-1 actvt/unblock do not take effect.  If there are higher-order length dimensions that would cause the instruction to continue, the EOD1 activate/unblock side effects take place.   For example if the actual remaining length is 3x1x1 (encoded value would be 3x0x0 in this case), the EOD1 activate/unblock side effects would be triggered because dimension 3 is not done.

When in microthread , 4-D mode and providing the overall vector length, and another operand terminates the thread due to term-on-FIFO-empty or term-on FIFO-full, all end-of-vector activate/unblock actions from all operands are suppressed unless the current dimension 2 length is 1.

To use a 4-D fabric DSR, the XDSR ID of a 4-d fabric DSR should be used in the DSR type field.  .

Unlike 4-D memory vectors, the length in the DSR is limited to 16 bits.  However, Bits 23:16 of the length field can be set to either all-0 or all-1 using the LM bit in the DSR (bit 46).  Dimension breaks (in the XDSR) are limited to the boundaries of bits 4:3, 8:7, 12:11, and 16:15; an attempt to put a dimension break at the 20:19 boundary is undefined.  If bits 23:16 are set to all-1, the most significant dimension must be infinite  or behavior is undefined. (The easiest way to meet this constraint is to always have the infinite dimension in the upper 2 nibbles and place a dimension break at bits 16:15).

The way the length bits in the DSR are updated in various modes is identical to 4-D memory vectors except that the upper bits are not present either in the DSR or the shadow-DSR used for normal-mode; bits 23:16 are either always all-1 or all-0.  The “save length” bit in the DSR modifies the way length is saved in the same way as the save-address bit does in a 4-D memory DSR.

Any number of dimensions from 2 to 4 is allowed, just as for 4-D memory DSRs.  

Some examples of usage models:

- Normal mode NxM, with length provided by DSR.  Here the upper length bits should be set to all zero and only a single dimension-break bit set.
- Microthread mode NxM with auto-restart.  Same as above, but auto-restarted to continue the same pacing.  This can be mixed with the self-block and ut-unblock feature to achieve other effects.
- Normal mode 0xNxM with length from another operand.  Save-Length (bit 36) of DSR set to 1.  This allows the DSR to set a pacing of sideband commands where the pacing carries over from one instruction invocation to the next.  By using a 3-D vector with save-length, the lower two dimensions’ lengths are always saved.  The upper bits should be programmed to all zero with a dimension break between bits 16:15, and one other break in the lower 4 nibbles.
- InfxNxM with DSR providing length – and unending stream of data with sideband advance/reset commands.  Here the upper length bits should be set to all-1 with a dimension break between bits 16:15 and one other dimension break in the lower 4 nibbles.

In the latter two cases, a 3-D DSR can be used without having to use up a full nibble to encode the upper dimension.

Note that if the destination DSR is NOT providing overall vector length, the most significant dimension’s length **does not decre****ment**.  This means that end-of-dim-2 sb\_adv/sb\_rst side effects may not behave the way that might be expected in this case if the DSR is 2-D.  A 2-D DSR in this case, when dim-1 ends, will always send sb-adv/sb-rst side effects for end-of-dim-2 if the dim-2 length is 0 or 1; otherwise, it will always send sb-adv/sb-rst side effects for end-of-dim-1.  To remedy this, convert it to a 3-D vector (e.g. use 0xMxN instead for MxN) so that the 2nd dimension’s length will decrement.

## Input fabric vectors

### 32-bit fabric-index mode

The fabric format for 32-bit sparse wavelets has changed.  The first 16 bits received is the index and the following 32-bits is the data.  Unlike in Schrodinger, the index is not replicated.  Each 32-bit operation consumes three half-wavelets from the input queue.  As with Schrodinger, Execution is limited to SIMD-2.

### Fabric index and fabric data as address mode

On Schrodinger, fabric index mode and fabric data as address mode are not allowed to access configuration memory.  This restriction is lifted on Heisenberg.  Additionally, when in fabric-index mode or fabric-data-as-address mode, it is allowable for the both configuration memory and main/memory dcache to be accessed in the same vector.  Configuration memory accesses are restricted by hardware to SIMD-1 and within any single operand, will never be mixed in the same cycle as a main memory or dcache access.

On Schrodenberg, 16-bit indices ae used for fabric-index mode.  These indices are zero extended to 1 bits before being used as in index.

 On Schrodenberg, 16-bit addresses are used for fabric data as address mode.  The upper  bits of the address are taken from the  DSR, meaning that data-as-address mode is limited to aligned 128KB windows of memory.

### Activate/unblock of threads

The activate/unblock actions at termination can select either a task or a thread.  There is one extra bit in the DSR to make this selection for zero-length termination and another for term-on-ctrl.  When set, the unblock/activate action takes place on a thread rathere than a task.  “color” field 0-3 is for RX DMA threads, 8-11 is for TX dma threads, and 16-27 is for uthreads.  All others are undefined.  Activating a microthread has no meaning.

## 1-D Padding skip vectors

1-D padding skip vectors are mostly the same as 1-D memory vectors except:

- Stride is always 1
- At the end of each instruction cycle, the address always advances to an aligned boundary, either 2, 8, 16, or 32 words, as specified in the DSR.

Since the address always aligns at the end of a cycle boundary, this DSR type must be used with care.  The intention is that these DSRs are used with instructions which would always execute at a SIMD-width which is the same as the alignment boundary except in cases where padding needs to be skipped over.  For example, another operand could be an interleaved or 2-D padding skip DSR which skips padding multiple times while iterating over a tensor; operands using 1-D padding skip DSRs would auto-align each time the other operand skips padding at the end of the other operand’s dimension-1.

## 2-D Padding skip vectors

2-D padding skip vectors are mostly a simplified 4-D DSR.  In fact, if the amount of padding to skip is known in advance, a 4-D DSR can be used as a replacement for 2-D padding skip DSRs, but they require an XDSR while 2-D padding-skip DSRs do not.

2-D padding skip vectors differ from 4-D memory DSRs as follows:

- Length is 16 bits and dimension format is always 8 bits for dim-2 and 8 bits for dim-1.  No dim-3 or dim-4.
- Dimension 1 stride is always 1.
- There is no stride programmed for end-of-dimension-1.  Instead, the stride is however many words are needed to align the address to the next 8-, 16-, or -32-word boundary after the final operand of dimension 1.  Alignment type is determined by the DSR.
- The 8-bit length reload value for dimension-1 is stored in the DSR.
- Because there is no length reload value for dimension-2, length recharge of dimension-2 is not available.
- Operand-as-address mode is not allowed.

As with 4-D memory DSRs, if used with vector predication and conditional address update mode, the DSR’s length field is adjusted only for predicated-true operations.  2-D Padding skip DSRs with conditional address update in a vector predicated instruction will not be considered for use as the overall vector length.

## Interleaved vectors

Interleaved DSRs are intended to be used to work with interleaved data as required by the SIMD-32 FMAC instructions.

There are three interleaved formats: 8x4, 16x2, and 16x4 with the type of interleaving specified in the DSR.  The specific patterns used by each are discussed in detail below.

There are two variants of the interleaved DSR format.  There is a SIMD-32 and a non-SIMD-32 variant.  The only difference between the two is that the SIMD-32 variant will cause SIMD-32-capable instructions to execute SIMD-32 when used as a destination operand.  Using the SIMD-32 variants for destination operands of instructions not capable of SIMD-32 will result in undefined behavior.

The interleaved DSR is a specialized 2-D DSR. The length is always two dimensions, with 1 bits for dimension 1 and  bits for dimension 2.  However, it is expected that dimension 2 would not normally use the full  bits.

The dimension-1 reload value comes from the DSR and is limited to 10 bits, so dimension-1 lengths which require more than 10 bits to encode are not usable.

Most features of 4-D DSRs can be used with interleaved DSRs.  The exceptions are:

- Address-as-operand mode is not supported.
- Length recharge is not supported for dimension-2.
- used in single-step mode, JT1 is always used as the jump target register; the bits in the DSR which normally encode the JTR are used for length reload.

As with 4-D memory DSRs, if used with vector predication and conditional address update mode, the DSR’s length field is adjusted only for predicated-true operations.  Interleaved DSRs with conditional address update in a vector predicated instruction will not be considered for use as the overall vector length.

### 8x4 interleaved

The 8x4 DSR works with a memory layout which interleaves four 1-D row vectors using a block size of 16 words.  If the vector length is not a multiple of 16 words, the final block is always padded to 16 words.  An example memory layout for a length 35 1-D row is shown below.

**Table 10 8x4 interleaving memory layout for a length 35 16-bit vector**
| **Address ****offset ****range**** ** | **Memory contents** |
| --- | --- |
| 0-15 | Row A words 0-15 |
| 16-31 | Row B words 0-15 |
| 32-47 | Row C words 0-15 |
| 48-63 | Row D words 0-15 |
| 64-79 | Row A words 16-31 |
| 80-95 | Row B words 16-31 |
| 96-111 | Row C words 16-31 |
| 112-127 | Row D words 16-31 |
| 128-143 | Row A words 32-34; Padding words 35-47 |
| 144-159 | Row B words 32-34; Padding words 35-47 |
| 160-175 | Row C words 32-34; Padding words 35-47 |
| 176-191 | Row D words 32-34; Padding words 35-47 |

The same memory format is used regardless of the operand size.  A 192-word block of memory as in the example above can accommodate a 48x4 16-bit operand or a 24x4 32-bit operand.

The starting address of an 8x4 interleaved DSR is expected to be aligned on a 64-word boundary.  If R4-indexing is used, the index (scaled, if scaling enabled) must be 16-word aligned and the sum of the scaled index and base must be 64-word aligned. Dimension 1 length is expected to be the 1-D row length, minus 1 (recall that multi-D tensors encode the length of all but the most significant dimension as length-1).  When using the non-SIMD-32 DSR variant, Dimension 2 starting length is expected to be 4.  Dimension 2 starting length is expected to be 1 for the SIMD-32 variant.  It is permissible for the dimension 2 length to be 0 if another operand will be setting the overall vector length for the instruction.  The dim-1 reload value in the DSR is expected to be the same as the dimension-1 length.

The above expectations can be violated if it is desirable for some reason to process only a portion of a tensor.  However, the address and length fields must be consistent with values that are possible when starting from the above conditions and advancing part-way through the tensor.  It is permissible for dimension-2 to be larger than 4 (or 1) if it is for some reason desirable to process the tensor multiple times in the same instruction, but this is not expected to be a normal use case.

The DSR operates in SIMD-32 mode if the DSR is the SIMD-32 variant, and is either the destination or post-swap src0 operands.  In all other cases, including for the post-swap src1 operand of a SIMD-32 instruction, it operates in non-SIMD-32 mode.

When in SIMD-32 mode, all of rows A, B, C, and D are processed in parallel.  For example, an FMACH in 8x4 mode will process row A, B, C, D 0-7 in the first cycle then A, B, C, D 8-15 in the second cycle, and so on.  An FMACHS in 8x4 mode would process rows A, B, C, D 0-15 in the first cycle, then A, B, C, D 16-31 in the second cycle, and so on.  Any padding at the end of the rows is skipped.  It is not read by source operands and is not written by destination operands.

When used in non-SIMD-32 mode, row A will be processed first, then row B, row C, and finally row D.  Row A words 0-15 first, then skip to row A 16-31, etc.  At the end of row A, any padding is skipped, and the address is reset to the start of row B which is then processed in turn, and so on.  The address at the end of the operation after completing row D will be back to the start of row A.

When used in non-SIMD-32 mode, operations can happen up to SIMD-16 if all conditions for SIMD-256b (16-bit operands) or SIMD-512 (32-bit operands) are met, but are allowed to happen at lower SIMD widths.  There will always be a SIMD-break when the end of a 16-word block is reached.  

The algorithm for updating address and length within the DSR on a cycle-by-cycle basis is shown below.

```text
If (start_of_op && r4_indexed)
   Address = address + r4
If (simd_width >= 1) {
       // In SIMD-32 mode, simd_width is considered to be the number of operations per row, not the
       // the total number of operations.
       // Note: for SIMD-32 mode, the SIMD width is expected to be 8 (4 for FMAC48H) except
// possibly on the last cycle of the operation where it can be dim_1_length+1.
   Address = Address + simd_width * (opsze_64 ? 4 : opsz_32 ? 2 : 1)
   If (dim_1_length == simd_width-1) {
      Dim_1_length = dsr.dim_1_reload value
      Address[msb:6] -= (opsz_64 ? dsr.dim_1_reload_value[7:2]: opsz_32 ?
                         dsr.dim_1_reload_value[7:3] : dsr.dim_1_reload value[7:4])
      If (!simd_32_mode) {
Address[5:4] += 1 // Note, this wraps back to 0 when address[5:4] is 3.
      } else {
		Address[5:4] = 0
      }
      Address[3:0] = 0
      If (dim_2_length != 0 && dim_2_length != 0xff) {
         // Dimension-2 length is updated only if it is non-zero and non-infinite
         // This follows the same rules as 4-D memory DSRs for the most significant dimension.
         Dim_2_length -= 1
         If (dim_2_length == 0 && dsr_is_used_for_instruction_length) {
            Signal_final_cycle()
         }
       }
   } else if (Address[3:0] == 0) {
      // End of 16-word block; advance to next one.
      Address += 48
          Dim_1_length -= simd_width
   } else {
      // simd_width will never exceed dim_1_length+1,
      // and will never wrap past a 16-word boundary.
      Dim_1_length -= simd_width
   }
}
```

As with 4-D memory DSRs, normal-mode operations do not normally modify the actual DSR state, but rather use a local copy of the DSR state, leaving the original DSR intact.  Enabling save-address mode changes this behavior in the same way it does for 4-D DSRs (address and dim1 of length are always saved in DSR; dim2 of length is saved in DSR only if it is being used for the overall instruction length).  

### 16x2 interleaved DSRs

16x2 interleaved DSRs have a memory format that interleaves two vectors using a block size of 32 words.  When vectors are not a multiple of 32 words, padding is inserted.  An example of a length 67 16-bit tensor is shown below.

**Table 10 16x2 interleaving memory layout for a length 67 16-bit vector**
| **Address ****offset ****range**** ** | **Memory contents** |
| --- | --- |
| 0-31 | Row A words 0-31 |
| 32-63 | Row B words 0-31 |
| 64-95 | Row A words 32-63 |
| 96-127 | Row B words 32-63 |
| 128-159 | Row A words 64-66; Padding words 66-95 |
| 160-191 | Row B words 64-66; Padding words 66-95 |

Generally, everything stated about 8x4 interleaving applies here as well.  Differences are:

- Only 2 rows instead of 4; block size is 32 instead of 16.
- Expected dim-2 length is 2 instead of 4 for non-simd-32 variant.
- If R4-indexing is used, the index (scaled, if scaling enabled) must be 32-word aligned and the sum of the scaled index and base must be 64-word aligned.

The DSR update algorithm is mostly the same.  It is repeated here with modifications from 8x4 mode highlighted in yellow.

```text
If (start_of_op && r4_indexed)
   Address == address + r4
If (simd_width >= 1) {
       // In SIMD-32 mode, simd_width is considered to be the number of operations per row, not the
       // the total number of Operations.
       // Note: for SIMD-32 mode, the SIMD width is expected to be 16 (8 for FMAC48H) except
// possibly on the last cycle of the operation where it can be dim_1_length+1
   Address = Address + simd_width * (opsize_64 ? 4 : opsz_32 ? 2 : 1)
   If (dim_1_length == simd_width-1) {
      Dim_1_length = dsr.dim_1_reload value
      Address[14:6] -= (opsz_64 ? dsr.dim_1_reload value[7:3] :
                     opsz_32 ? dsr.dim_1_reload value[7:4] : dsr.dim_1_reload value[7:5])
      If (!simd_32_mode) {
        Address[5] += 1
      } else {
		Address[5] = 0
      }

      Address[4:0] = 0
      If (dim_2_length != 0 && dim_2_length != 0xff) {
         // Dimension-2 length is updated only if it is non-zero and non-infinite
         // This follows the same rules as 4-D memory DSRs for the most significant dimension.
         Dim_2_length -= 1
         If (dim_2_length == 0 && dsr_is_used_for_instruction_length) {
            Signal_final_cycle()
         }
       }
   } else if (Address[4:0] == 0) {
      // End of 32-word block; advance to next one.
      Address += 32
          Dim_1_length -= simd_width
   } else {
      // simd-width will never exceed dim_1_length+1,
      // and will never wrap past a 32-word boundary.
      Dim_1_length -= simd_width
   }
}
```

### 16x4 interleaved DSRs

16x4 interleaved DSRs have a memory format that interleaves four vectors using a block size of 32 words.  When vectors are not a multiple of 32 words, padding is inserted.  An example of a length 70 16-bit tensor is shown below.

**Table 10 16x4 interleaving memory layout for a length 70 16-bit vector**
| **Address ****offset ****range**** ** | **Memory contents** |
| --- | --- |
| 0-31 | Row A words 0-31 |
| 32-63 | Row B words 0-31 |
| 64-95 | Row C words 0-31 |
| 96-127 | Row D words 0-31 |
| 128-159 | Row A words 32-63 |
| 160-191 | Row B words 32-63 |
| 192-224 | Row C words 32-63 |
| 225-255 | Row D words 32-63 |
| 256-287 | Row A words 64-69; Padding words 70-95 |
| 288-319 | Row B words 64-69; Padding words 70-95 |
| 320-351 | Row C words 64-69; Padding words 70-95 |
| 352-383 | Row D words 64-69; Padding words 70-95 |

Generally, everything stated about 8x4 interleaving applies here as well.  Differences are:

- Block size is 32 instead of 16.
- Alignment of start of row A is expected to be 128 words instead of 64 words.
- If R4-indexing is used, the index (scaled, if scaling enabled) must be 32-word aligned and the sum of the scaled index and base must be 128-word aligned.

The DSR update algorithm is mostly the same.  It is repeated here with modifications from 8x4 mode highlighted in yellow.

```text
If (start_of_op && r4_indexed)
   Address == address + r4
If (simd_width >= 1) {
       // In SIMD-32 mode, simd_width is considered to be the number of operations per row, not the
       // the total number of operations.
       // Note: for SIMD-32 mode, the SIMD width is expected to be 16 except possibly on the last
       // cycle of the operation where it can be dim_1_length+1
   Address = Address + simd_width * (opsz_64 ? 4 : opsz_32 ? 2 : 1)
   If (dim_1_length == simd_width-1) {
      Dim_1_length = dsr.dim_1_reload value
      Address[14:7] -= (opsz_64 ? opsz_32 ? dsr.dim_1_reload value[7:3] :
                     opsz_32 ? dsr.dim_1_reload value[7:4] : dsr.dim_1_reload value[7:5])
      If (!simd_32_mode) {
        Address[6:5] += 1
      } else {
		Address[6:5] = 0
      }
      Address[4:0] = 0
      If (dim_2_length != 0 && dim_2_length != 0xff) {
         // Dimension-2 length is updated only if it is non-zero and non-infinite
         // This follows the same rules as 4-D memory DSRs for the most significant dimension.
         Dim_2_length -= 1
         If (dim_2_length == 0 && dsr_is_used_for_instruction_length) {
            Signal_final_cycle()
         }
       }
   } else if (Address[4:0] == 0) {
      // End of 32-word block; advance to next one.
      Address += 96
          Dim_1_length -= simd_width
   } else {
      // simd-width will never exceed dim_1_length+1,
      // and will never wrap past a 32-word boundary.
      Dim_1_length -= simd_width
   }
}
```

## Circular buffer and FIFO changes

### FIFO Words required

In Heisenberg, the FIFO-words-required and FIFO-full-width-words-required fields have been removed from the DSRs and placed in their own configuration registers.

Each of the FIFO capable DSRs (dds4-dds11 and s1ds4-s1ds11) has an associated register with these fields.  Both fields have been extended to 5 bits to allow for wider SIMD width.  On write to the address field by DSR load, CPDS, SETDSA, or memory-mapped write, both fields are always set to zero.  Otherwise, update of the fields remains the same as in prior architectures except as explained below for wider SIMD widths.  

The registers are readable from the system configuration interface for debug purposes, but are not writable from either microcode or the system configuration interface.  They cannot be read by microcode.

### Relocation of fields from XDSR to DSR and XDSR reformat

The FIFO jump target register ID and the Unconditional push/pop control has been relocated to the DSR.  The Jump target ID shares the upper two bits of the UTID field in bits 45:43. The DSR’s Single-step-jump-on-complete bit in is moved to the lsb of the UTID field, bit 42.  The Unconditional push/pop bit is moved from the XDSR to the DSR, taking bit 40 where the single-step jump on complete bit was formerly located.  

Additionally fields have been shifted in the XDSR for better formatting in order to keep related bits contiguous.

### DMA FIFOs

When using a DMA engine’s FIFO, the DMA FIFO DSR type must be used.  This is identical to the standard FIFO/Circular buffer DSR, but the type field is 0b1100.

### Enhanced Circular buffer and FIFO DSRs

Enhanced Circular buffer FIFO DSRs use the Version 2 Circular buffer/FIFO XDSR format.

The V2 XDSR format requires base address of FIFOs is aligned on a 16-word boundary (lower 4 lsbs of the base address is implicitly 0x0) and the FIFO size is a multiple of 16 words (lower 4 lsbs of the limit address is implicitly 0xf).

The V2 XDSR format provides a 2-bit field for both source and destination which places the DSR into one of four modes.

- Mode 0: Unenhanced mode.  No different from a normal FIFO/circular buffer
- Mode 1: SIMD-256b mode
- Mode 2: 4-D mode
- Mode 3: SIMD-256, 4-D mode

The new modes are described in the sections below.

#### SIMD-256b mode circular buffers and FIFOs

SIMD-256b mode is intended to be used when it is known that all operations can execute at SIMD-256b except for perhaps the last operation of a vector where it is desirable to skip padding.  It can also be used in conjunction with other operands which are used for padding skip, such as 2-D padding skip DSRs.  In this case, padding will be skipped by the circular buffer/FIFO operand any time the other operand skips padding.  This can be useful to avoid having to provide a stride register required for SIMD-256b, 4-D mode operation (see below).

When in SIMD-256 mode, the behavior of circular buffers and FIFOs changes as follows:

- The address must always be 16-word aligned.  Using an address which is not 16-word aligned will result in undefined operation.
- At the end of each instruction cycle which reads or writes any data from the circular buffer/FIFO, the pointer is advanced to the next 16-word boundary regardless of the actual SIMD width of the instruction.
- Maximum SIMD width is SIMD-16 for 16-bit operations or SIMD-8 for 32-bit operations.  (Circular buffers/FIFOs not in SIMD-256b mode are limited to SIMD-128b).
- FIFOs require 16 words to be available in the FIFO to execute, even if the remaining instruction length or other factors would require less.  When insufficient words are available, the operation will suspend or terminate according to the mode bits in the DSR.  When suspending or performing a FIFO jump, both the words-required and full-width-words-required registers of the opposite DSR will be set to the number of words needed to make 16 words available.
- When a SIMD-256b FIFO is pushed or popped, it will always decrement its own words-required and full-width-words-required by 16, regardless of the SIMD width.  (More accurately, it sets them to zero since the maximum allowable value is 16, and it is never decremented below zero.)
- Padding words that are skipped are not read (source DSR) or written (destination DSR).
- Vector predication may not be used with instructions which access SIMD-256b FIFOs.

#### 4-D mode circular buffers and FIFOs

4-D mode is intended to be used to skip padding at the end of 1-D vectors or the inner dimension of 2-D vectors under conditions where SIMD-256b operation is not possible.  While the hardware supports up to 4 dimensions, at most three are likely to be useful.  4-D mode operation is limited to SIMD-128b (SIMD-8 16-bit; SIMD-4 32-bit).

When in 4-D mode, the behavior of circular buffers and FIFOs changes as follows:

- The length field becomes a multi-dimensional length, similar to 4-D memory DSRs.
- As with 4-D memory DSRs, the lower dimensions of the length field are encoded as dim\_length-1.
- Bit 54 in the DSR sets bits 23:16 of the length to either all-zero or all-1.
- 4 bits of dimension break are stored in the XDSR.  This is common to both the src1 and destination DSRs.  At least one bit must be set; at most 3 bits may be set.
- If length bits 23:16 are set to all-1, they must be their own dimension (dimension break bit 3 **must** be set).  The intention is to set the upper dimension to infinite length.
- End of dimension-1 always causes a SIMD-break (same as a 4-D memory DSR).
- Bits 51:48 of the DSR are always a pointer stride register used for length reload for all dimensions, including the most significant dimension.  (Bits 23:16 of the length are invariant and do not need to be reloaded.)
- Operand-as-address mode is not available.
- If in single-step mode and the DSR is used to provide the single-step jump target register, JT1 is always used.
- When the last word from the end of dimension-1 is consumed, the address will advance to the next 16-word boundary beyond the final word consumed.
- Padding words that are skipped are not read (src DSR) or written (destination DSR).
- Saving of the length field in the DSR follows all of the same rules as a 4-D memory DSR:
  - In microthread mode or single-step mode, or if save-address is set, the lower dimensions are always written to the DSR, even when the DSR is not used for vector length.  (For a FIFO type DSR these conditions are always true.)
  - The upper dimension of the length field is modified in the DSR only under limited conditions.
    - Upper dimension is non-infinite, AND
    - The DSR is used for vector length, AND
    - The DSR is in single-step or microthread mode, or if there is a FIFO jump.

At the end of dimension 1, if skipping padding would cause the FIFO pointer to cross over the other FIFO pointer in the padding-skip region, the hardware will not perform the operation.  For example, if attempting to push a FIFO which is nearly full would cause the write pointer to skip over the read pointer which is in the padding-skip region, the push would not be done.  Likewise, if attempting to pop from an nearly empty FIFO which would cause the read pointer to pass the write pointer inside the padding-skip region, the pop would not be done.

Hardware prevents pushes/pops when all of the following are true:

- Dimension 1 remaining length is 8 or fewer for 16-bit operands, 4 or fewer for 32-bit operands, or 2 or fewer for 64-bit operands.
- The other FIFO pointer is in the padding region that will be skipped by pushing/popping all remaining words in dimension 1.
- FIFO wraparound does not prevent popping of all remaining words in dimension 1 in a single cycle.

Note that even if other factors would limit the number of words pushed/popped to less than the dimension 1 remaining length, the operation will **not** be performed.

When an operation is not performed, the FIFO action for empty/full is performed (jump/terminate/suspend/fault).  In the case of suspend or jump, both FIFO-words-required and FIFO-full-width-words-required will be set to the number of words required for the other pointer to advance to the next 16-word aligned boundary.

Example:

- FIFO starts at 0 and ends at 0xff.
- Write pointer is at 0x2a, wrap bit 1
- Read pointer is at 0x34, wrap bit 0
- Remaining dimension-1 length is 8
- Operand size is 16-bits.
- Action on full is SUSPEND

A push of 8 words would end with the write pointer 0x32, then with padding skip would advance to 0x40.  This passes the read pointer at 0x34 and would lead to an illegal FIFO state.  In this case, no push is performed since the dimension 1 length is less or equal to 8, even though up to 7 words could legally be pushed without violation.  The instruction will instead suspend, setting both FIFO-words-required and FIFO-full-width-words-required to 12, which is the number of words the read pointer must advance before the write can be safely performed.

In most cases, when performing a vectorized FIFO operation, the hardware will see that the **next** operation will fail due to FIFO full/empty and will perform the full/empty action at the time the final push/pop happens.  In situations described above, there is no hardware prediction, and an extra execution cycle will be used to detect the condition and then perform the FIFO action.  In most cases, this has perhaps a minor performance impact but makes no functional difference.   However, when using single-step mode with FIFO-jump-on-last enabled, the “last” condition will not be detected on the final legal push/pop.  This would likely lead to unpredictable results.

This behavior can be avoided for pops if the push side of the FIFO can never leave its pointer in the padding skip region.  For example, if using SIMD-256 FIFO mode to push.

Avoiding this behavior on the push side of the FIFO is more complicated.  It requires both ensuring that the read pointer can never be in a padding skip region, AND that the FIFO size is an integer multiple of the block size.  block size is the number of words in dimension 1 rounded up to a 16-word boundary: (dim\_1\_length + 15) % 16.

As with 4-D memory DSRs, if used with vector predication and conditional address update mode, the DSR’s length field is adjusted only for predicated-true operations.  4-D circular buffer/FIFO DSRs with conditional address update in a vector predicated instruction will not be considered for use as the overall vector length.

#### 4-D, SIMD-256b circular buffers and FIFOs

4-D, SIMD-256b mode is intended to be used to skip padding at the end of the inner dimension of 2-D vectors under conditions where SIMD-256b operation is possible.  While the hardware supports up to 4 dimensions, at most three are likely to be useful. 

When in 4-D mode SIMD-256b mode, the behavior of circular buffers and FIFOs is modified as described above in the bullet lists in the sections for both 4-D and SIMD-256b operation.

### Activate/unblock of threads

On zero-length termination of a FIFO vector, instead of a task, a thread can be selected for activate/unblock.  Extra bits have been added to the XDSR, one for destination, and one for source. When set to 1, the “color” field is interpreted as a thread ID with thread 0-3 for RX DMA, 8-11 for TX DMA and 16-27 for microthreads.  Activating a microthread has no meaning.

### FIFO push/pop stall optimization

When there is a back-to-back push/pop of the same FIFO and the pop tries to read the data just pushed, it will stall waiting for that memory write to complete.  In most cases, there needs to be two instructions between the push and pop to avoid the stall.  In the case of a dot product doing a push, there needs to be 7 cycles between the push and the pop.   

In cases where the pop instruction is running as a microthread and becomes “ready” from the push, there are usually two cycles between push and pop naturally because of wake-up and arbitration time.  This isn’t necessarily always the case, though.  For example, if the push instruction runs for more than one cycle, the initial cycle may wake up the “pop” microthread and then the “pop” microthread will see the result of two or three cycles worth of “push” and possibly try to pop it all at once, resulting in a stall.  (If the push is running at the same SIMD width as the pop, this is generally not an issue, though, since the pop cannot catch up.)

More concerning for performance is the dot product push to pop latency.  In order to avoid unnecessary stalls, the following mechanism is put in place:

- An instruction with a non-DMA source FIFO DSR will use an older version of the destination FIFO’s pointer which represents an address which can be popped from without stalling.
  - For non-dot-product pushes, this address will differ from the real destination address when there is a push within two cycles of the pop.
  - For dot-product pushes, this address will differ from the real destination address when there is a dot product push within 7 cycles of the pop
- If the pop instruction executes for multiple cycles, the destination pointer is continually updated as the pipeline advances, but always kept to a safe address which will eliminate stalls.
- Updates to “FIFO words required” by dot-product pushes is delayed, generally by 5 cycles, to prevent waking up any waiting thread too early.
- Setting FIFO-words-required by pop instructions has to take into account that there are up to two pushes which have already updated FIFO words-required which were not taken into account.  The ‘set’ value is reduced by the number of words pushed in these two cycles, if any.
- There can also be simultaneous sets of FIFO words-required by a pop and a push.    In this case the “set” effect takes place first and then the decrement from the “push”.
- Task activations cause by dot-product FIFO pushes, both conditional and unconditional are also delayed by 5 cycles.  The decision on whether to do a conditional activate on push is based on the state of FIFO words-required at the time words-required is updated.
- In cases where dot product pushes are already in the pipeline, and new non-dot-product push, along with its side effects, will be delayed the same as a dot-product push.  This delay remains in effect until all of the pushes are drained from the pipeline.
- If an instruction would terminate because of a FIFO term-on-empty, fault-on-empty, or jump-on-empty, and it is using a not-up-to-date destination pointer, it will stall until it is using the latest destination pointer.
- QEMPTY/QFULL/QAVAIL/QDEPTH instructions will always see the most up-to-date destination FIFO pointer.
- A write to the destination DSR address from a memory-mapped write, a DSR load instruction, from a CPDSA, or from a CPDS instruction will invalidate any pending updates to fifo-words-required by prior pending writes.  Any conditional activates from FIFO pushes are also discarded, though unconditional activates will always take effect.  Future Pop instructions will also not look down the pipeline past the new write when determining the destination FIFO address to use.

This feature can be disabled by setting bit 4 of misc\_cfg register 1.

## 4-D memory DSR changes

### Vector length determination with vector predicates and conditional address update

When a 4-D memory DSR is used in a vector predicated instruction with conditional address update, its length is decremented only for predicated-true operations; this is unchanged from Schrodinger.  Schrodinger places a constraint that such DSRs are not allowed to be used for overall instruction length, which requires either making sure a higher-precedence DSR provides the length or the most-significant dimension is 0 length.  Heisenberg hardware excludes 4-D memory DSRs with conditional address update in vector predication instructions from consideration for overall length, so it is no longer necessary to make sure the upper dimension is 0 length.

### XDSR formatting and stride extension

The stride field in the XDSR has been extended to 16 bits.  On Schrodenberg,

The XDSR format has been revised slightly to keep related bitfields sequential.

Likewise,  stride registers Schrodenberg

**10**
|  |  |
| --- | --- |
|  |  |
|  |  |
|  |  |
|  |  |
|  |  |

**10**
|  |  |
| --- | --- |
|  |  |
|  |  |
|  |  |
|  |  |
|  |  |
|  |  |
|  |  |
|  |  |

# Misc. config register changes

The original misc\_cfg register is now misc\_cfg\_0 and has been modified as shown below.  Additions in green.  misc config register, misc\_cfg\_2, ha been added to hold expansion bits.

**Table 11: Miscellaneous configuration register 0 format**
<table>
  <thead>
    <tr>
      <th>15:11</th>
      <th>Control entry point offset, in units of data entry point words.</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>10:9</td>
      <td>Scale value for per-queue control entry point offset<br>0 = 8 words (4 instructions) per step<br>1 = 16 words (8 instructions) per step<br>2 = 32 words (16 instructions) per step<br>3 = 64 words (32 instructions) per step.</td>
    </tr>
    <tr>
      <td>8</td>
      <td>New task resets SP to 0x6000 on task start</td>
    </tr>
    <tr>
      <td>7</td>
      <td>Microthread re-arbitration happens every cycle within the same priority.  (if 0, microthreads run until unable to proceed so long as no higher priority thread is waiting).</td>
    </tr>
    <tr>
      <td>6:5</td>
      <td>Main thread priority</td>
    </tr>
    <tr>
      <td>4</td>
      <td></td>
    </tr>
    <tr>
      <td>3:2</td>
      <td>Control entrypoint size<br>00 – two instructions (4 words)<br>01 – four instructions (8 words)<br>10 – eight instructions (16 words)<br>11 – undefined (do not use this encoding)</td>
    </tr>
    <tr>
      <td>1</td>
      <td>Non-control entry entrypoint size<br>0 – four instructions (8 words)<br>1 – eight instructions (16 words)</td>
    </tr>
    <tr>
      <td>0</td>
      <td>DSR Index scale enable</td>
    </tr>
  </tbody>
</table>

**Table 11: Miscellaneous configuration register 1 format**
<table>
  <thead>
    <tr>
      <th>15:13</th>
      <th>Main thread forward progress counter initial value.  Set to 7 to disable. See section 27.</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>12:10</td>
      <td>Microthread forward progress counter initial value. Set to 7 to disable. See section 27.</td>
    </tr>
    <tr>
      <td>9:8</td>
      <td>Thread forward progress counter update rate.  See section 27.<br>00: Disabled<br>01: Full rate<br>10:  Half rate<br>11: Quarter rate</td>
    </tr>
    <tr>
      <td>7</td>
      <td></td>
    </tr>
    <tr>
      <td>6</td>
      <td>Non-SIMD-32 sparsity optimization disable</td>
    </tr>
    <tr>
      <td>5</td>
      <td>Disable FMA early terminate power optimization when performing x = x + 0. </td>
    </tr>
    <tr>
      <td>4</td>
      <td>FIFO push/pop stall optimization disable.</td>
    </tr>
    <tr>
      <td>3</td>
      <td>SIMD-32 sparsity optimization disable.</td>
    </tr>
    <tr>
      <td>2</td>
      <td>(On Schrodinger, this configuration bit was in the PCR)<br>Half-word Write optimization disable.  When set, this disables an optimization feature which merges back-to-back sequential half-word writes where the first is misaligned.  There is no functional change when disabled, though there may be a slight performance impact in some cases.</td>
    </tr>
    <tr>
      <td>1</td>
      <td>(On Schrodinger, this configuration bit was in the PCR)<br>Half-word Read optimization disable.  When set, an optimization feature which pre-reads the second half of a 32-bit word when a 16-bit access ends on an odd address and addresses are stride 1.  The pre-read halfword is then used in the next cycle instead of reading it from memory.  In most cases, there will be no functional impact when disabled.  The exception is when rules regarding spacing between writes and reads of the same address within the same instruction are not followed.</td>
    </tr>
    <tr>
      <td>0</td>
      <td>Disable FMA 2 cycle bypass optimization</td>
    </tr>
  </tbody>
</table>

**11**
|  |  |
| --- | --- |
|  |  |
|  |  |
|  |  |
|  |  |

# Instruction encodings

Instruction encodings are generally unchanged from Schrodinger, though new encodings are added.  The table below is replicated from the Schrodinger PRM, with the only difference being the addition of the 3src-extend, 2src-imm12, 2src-extened, 2src-imm5, and extr32 and dep32 formats.  Note that this means that bit 31 is no longer a reserved bit and must be zero in all other formats.

**Table 12: Major instruction encodings**
<table>
  <thead>
    <tr>
      <th></th>
      <th colspan="2">3</th>
      <th colspan="2">3</th>
      <th colspan="2">2</th>
      <th colspan="2">2</th>
      <th colspan="3">2</th>
      <th>2</th>
      <th colspan="3">2</th>
      <th colspan="2">2</th>
      <th colspan="2">2</th>
      <th colspan="3">2</th>
      <th>2</th>
      <th colspan="2">2</th>
      <th>1</th>
      <th colspan="2">1</th>
      <th>1</th>
      <th colspan="3">1</th>
      <th>1</th>
      <th>1</th>
      <th colspan="2">1</th>
      <th>1</th>
      <th colspan="2">1</th>
      <th colspan="3">1</th>
      <th></th>
      <th colspan="2"></th>
      <th colspan="3"></th>
      <th></th>
      <th></th>
      <th colspan="3"></th>
      <th></th>
      <th colspan="3"></th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td></td>
      <td colspan="2">1</td>
      <td colspan="2">0</td>
      <td colspan="2">9</td>
      <td colspan="2">8</td>
      <td colspan="3">7</td>
      <td>6</td>
      <td colspan="3">5</td>
      <td colspan="2">4</td>
      <td colspan="2">3</td>
      <td colspan="3">2</td>
      <td>1</td>
      <td colspan="2">0</td>
      <td>9</td>
      <td colspan="2">8</td>
      <td>7</td>
      <td colspan="3">6</td>
      <td>5</td>
      <td>4</td>
      <td colspan="2">3</td>
      <td>2</td>
      <td colspan="2">1</td>
      <td colspan="3">0</td>
      <td>9</td>
      <td colspan="2">8</td>
      <td colspan="3">7</td>
      <td>6</td>
      <td>5</td>
      <td colspan="3">4</td>
      <td>3</td>
      <td colspan="3">2</td>
      <td>1</td>
      <td>0</td>
    </tr>
    <tr>
      <td>3src</td>
      <td colspan="2">0</td>
      <td colspan="6">pt</td>
      <td colspan="3">0</td>
      <td>0</td>
      <td colspan="7">subop</td>
      <td colspan="3">S</td>
      <td colspan="6">src2</td>
      <td>s</td>
      <td colspan="3">t0</td>
      <td colspan="5">src0</td>
      <td colspan="5">s1t</td>
      <td colspan="7">src1</td>
      <td colspan="4">dt</td>
      <td colspan="6">dst</td>
    </tr>
    <tr>
      <td>3src-extended</td>
      <td colspan="2">1</td>
      <td colspan="6">pt</td>
      <td colspan="3">0</td>
      <td>0</td>
      <td colspan="10">subop</td>
      <td colspan="6">src2</td>
      <td>s</td>
      <td colspan="3">t0</td>
      <td colspan="5">src0</td>
      <td colspan="5">s1t</td>
      <td colspan="7">src1</td>
      <td colspan="4">dt</td>
      <td colspan="6">dst</td>
    </tr>
    <tr>
      <td>2src</td>
      <td colspan="2">0</td>
      <td colspan="6">pt</td>
      <td colspan="3">0</td>
      <td>1</td>
      <td colspan="16">subop</td>
      <td>s</td>
      <td colspan="3">t0</td>
      <td colspan="5">src0</td>
      <td colspan="5">s1t</td>
      <td colspan="7">src1</td>
      <td colspan="4">dt</td>
      <td colspan="6">dst</td>
    </tr>
    <tr>
      <td>2src – imm5</td>
      <td colspan="2">0</td>
      <td colspan="6">pt</td>
      <td colspan="3">0</td>
      <td>1</td>
      <td colspan="14">subop</td>
      <td colspan="2">i4</td>
      <td>s</td>
      <td colspan="3">t0</td>
      <td colspan="5">src0</td>
      <td colspan="5">s1t</td>
      <td colspan="7">src1</td>
      <td colspan="4">dt</td>
      <td colspan="6">dst</td>
    </tr>
    <tr>
      <td>dep16</td>
      <td colspan="2">0</td>
      <td colspan="6">pt</td>
      <td colspan="3">0</td>
      <td>1</td>
      <td colspan="3">1</td>
      <td colspan="2">1</td>
      <td colspan="2">1</td>
      <td colspan="3">0</td>
      <td colspan="6">len</td>
      <td>s</td>
      <td colspan="3">t0</td>
      <td colspan="5">src0/dst</td>
      <td colspan="5">s1t</td>
      <td colspan="7">src1</td>
      <td>Z</td>
      <td colspan="3">P</td>
      <td colspan="6">pos</td>
    </tr>
    <tr>
      <td>extr16</td>
      <td colspan="2">0</td>
      <td colspan="6">pt</td>
      <td colspan="3">0</td>
      <td>1</td>
      <td colspan="3">1</td>
      <td colspan="2">1</td>
      <td colspan="2">1</td>
      <td colspan="3">1</td>
      <td colspan="6">len</td>
      <td>s</td>
      <td colspan="3">t0</td>
      <td colspan="5">src0</td>
      <td colspan="5">s1t</td>
      <td colspan="7">src1</td>
      <td colspan="4">dt</td>
      <td colspan="6">dst</td>
    </tr>
    <tr>
      <td>2src – imm12</td>
      <td colspan="2">1</td>
      <td colspan="6">pt</td>
      <td colspan="3">0</td>
      <td>1</td>
      <td colspan="3">0</td>
      <td colspan="2">0</td>
      <td colspan="11">subop</td>
      <td>s</td>
      <td colspan="3">t0</td>
      <td colspan="5">src0</td>
      <td colspan="12">imm[5:0]</td>
      <td colspan="10">imm[11:6]</td>
    </tr>
    <tr>
      <td>2src-extended</td>
      <td colspan="2">1</td>
      <td colspan="6">pt</td>
      <td colspan="3">0</td>
      <td>1</td>
      <td colspan="3">0</td>
      <td colspan="2">1</td>
      <td colspan="11">subop</td>
      <td>s</td>
      <td colspan="3">t0</td>
      <td colspan="5">src0</td>
      <td colspan="5">s1t</td>
      <td colspan="7">src1</td>
      <td colspan="4">dt</td>
      <td colspan="6">dst</td>
    </tr>
    <tr>
      <td>dep32</td>
      <td colspan="2">1</td>
      <td colspan="6">pt</td>
      <td colspan="3">0</td>
      <td>1</td>
      <td colspan="3">1</td>
      <td colspan="2">L</td>
      <td colspan="2">p</td>
      <td colspan="3">0</td>
      <td colspan="6">len[3:0]</td>
      <td>s</td>
      <td colspan="3">t0</td>
      <td colspan="5">src0/dst</td>
      <td colspan="5">s1t</td>
      <td colspan="7">src1</td>
      <td>Z</td>
      <td colspan="3">P</td>
      <td colspan="6">pos</td>
    </tr>
    <tr>
      <td>extr32</td>
      <td colspan="2">1</td>
      <td colspan="6">pt</td>
      <td colspan="3">0</td>
      <td>1</td>
      <td colspan="3">1</td>
      <td colspan="2">L</td>
      <td colspan="2">p</td>
      <td colspan="3">1</td>
      <td colspan="6">len[3:0]</td>
      <td>s</td>
      <td colspan="3">t0</td>
      <td colspan="5">src0</td>
      <td colspan="5">s1t</td>
      <td colspan="7">src1</td>
      <td colspan="4">dt</td>
      <td colspan="6">dst</td>
    </tr>
    <tr>
      <td>1src0</td>
      <td colspan="2">0</td>
      <td colspan="6">pt</td>
      <td colspan="3">1</td>
      <td>0</td>
      <td colspan="3">0</td>
      <td colspan="2">0</td>
      <td colspan="12">subop</td>
      <td colspan="3">t0</td>
      <td colspan="5">src0</td>
      <td colspan="2">v</td>
      <td colspan="3">v</td>
      <td>v</td>
      <td colspan="2">v</td>
      <td colspan="3">v</td>
      <td>v</td>
      <td colspan="4">dt</td>
      <td colspan="6">dst</td>
    </tr>
    <tr>
      <td>1src0-extended</td>
      <td colspan="3">1</td>
      <td colspan="4">pt</td>
      <td colspan="3">1</td>
      <td colspan="4">0</td>
      <td colspan="4">0</td>
      <td colspan="2">0</td>
      <td colspan="7">subop</td>
      <td colspan="3">t0</td>
      <td colspan="5">src0</td>
      <td colspan="3">v</td>
      <td colspan="3">v</td>
      <td colspan="3">v</td>
      <td colspan="3">v</td>
      <td colspan="2">v</td>
      <td colspan="3">v</td>
      <td colspan="4">dt</td>
      <td colspan="3">dst</td>
    </tr>
    <tr>
      <td>1src1</td>
      <td colspan="2">0</td>
      <td colspan="6">pt</td>
      <td colspan="3">1</td>
      <td>0</td>
      <td colspan="3">0</td>
      <td colspan="2">1</td>
      <td colspan="12">subop</td>
      <td colspan="8">imm[8:4]</td>
      <td colspan="5">s1t</td>
      <td colspan="7">src1</td>
      <td colspan="4">dt</td>
      <td colspan="6">dst</td>
    </tr>
    <tr>
      <td colspan="2">1src1-extended</td>
      <td colspan="4">1</td>
      <td colspan="4">pt</td>
      <td colspan="4">1</td>
      <td colspan="3">0</td>
      <td colspan="5">0</td>
      <td colspan="3">1</td>
      <td colspan="7">subop</td>
      <td colspan="9">imm[8:4]</td>
      <td colspan="6">s1t</td>
      <td colspan="5">src1</td>
      <td colspan="4">dt</td>
      <td colspan="4">dst</td>
    </tr>
    <tr>
      <td>1srcsr</td>
      <td colspan="2">0</td>
      <td colspan="6">pt</td>
      <td colspan="3">1</td>
      <td>0</td>
      <td colspan="3">1</td>
      <td colspan="10">subop</td>
      <td colspan="17">imm[14:5]</td>
      <td colspan="7">src1</td>
      <td colspan="4">dt</td>
      <td colspan="6">dst</td>
    </tr>
    <tr>
      <td>1srcdr</td>
      <td colspan="2">0</td>
      <td colspan="6">pt</td>
      <td colspan="3">1</td>
      <td>1</td>
      <td colspan="13">subop</td>
      <td colspan="12">imm[14:7]</td>
      <td colspan="5">s1t</td>
      <td colspan="7">src1</td>
      <td colspan="4">i21</td>
      <td colspan="6">dst</td>
    </tr>
  </tbody>
</table>

v = Unused bit.   Should be set to zero.

pt = predicate or “.term”

subop = sub-opcode

S = swap src0 and src2 (bit 22 of 3src instructions)

s = swap src0 and src1 (bit 17)

t0 = src0 operand type

s1t = src1 operand type

dt = destination operand type

L = len\[4\]

src0 = Source 0 operand

src1 = Source 1 operand

src2 = Source 2 operand

dst = Destination operand

imm – immediate operand

i4 – immediate operand bit 4

i21 – immediate operand bits 2:1 (1srcdr)

Z = src0 is zero (deposit)

p = pos\[4\] for dep32 or imm\[4\] for extr32 when using an immediate src1 operand.

P = pos operand type (deposit) (0 = GPR; 1 = imm)

## 3-source opcodes

Some of the 3src opcodes on Schrodinger encode two instructions with the lsb of the src2 operand differentiating the two.  All GPRs on Heisenberg are 32-bit so this encoding no longer works.  The opcode sharing has been removed and the shared opcodes reassigned into the 3-source extended opcode space.

**Table 12: 3-source opcode changes**
| **Subop** | **Instruction** |
| --- | --- |
| 0x1 | FMACS – No longer shared with FMACE |
| 0x3 | FMACES – No longer shared with FMSES |
| 0x5 | FMSS – No longer shared with FMSE |
| 0x7 | FMACE.  On Schrodinger, this opcode is XMA8 |

## 3-source extended opcodes

**Table 12: 3src extended instruction subop encodings**
| **Subop** | **Instruction** |
| --- | --- |
| 0x0 | FMAC8H\_44 |
| 0x1 | FMAC8H\_45 |
| 0x2 | FMAC8H\_54 |
| 0x3 | FMAC8H\_55 |
| 0x4 | FMAC48H\_4 |
| 0x5 | FMAC48H\_5 |
| 0x6 | FMACSH |
| 0x7 | FMACHHE |
| 0x8 | FMSE |
| 0x9 | FMSE, src0/src2 swapped |
| 0xa | FMSES |
| 0xb | FMSES, src0/src2 swapped |
| 0xc | FMACD |
| 0xd | FMACD, src0/src2 swapped |
| 0xe | FMSD |
| 0xf | FMSD, src0/src2 swapped |

## New 1-source opcodes

**Table 12: New 1src0/1src1 instruction subop encodings**
| **Subop** | **Instruction** |
| --- | --- |
| 0x1a | FH28\_4 |
| 0x1b | FH28\_5 |
| 0x1c | FRINTH |
| 0x1d | FRINTS |
| 0x2c | TPZ16 |
| 0x2d | TPZ32 |
| 0x2e | UTERM |
| 0x2f | CTERM |
| 0x5a | XLAT4TO8 |
| 0x5b | PLOG |
| 0x5c | SXTD1664 |
| 0x5d | ZXTD1664 |
| 0x5e | PACK8 |
|  |  |
| 0x60 | FSSQR8\_4/FSSQR8H\_4 |
| 0x61 | FSSQR8S\_4 |
| 0x62 | FSSQR8\_5/FSSQR8H\_5 |
| 0x63 | FSSQR8S\_5 |
| 0x64 | FSSQRHS |
| 0x65 | FSSQRSH |
| 0x66 | FMAXEH |
| 0x68 | FS2D |
| 0x69 | FD2S |
| 0x6a | XP322FD |
| 0x6b | XP642FD |
| 0x6c | FD2XP32 |
| 0x6d | FD2XP64 |
| 0x6e | FSQRD |
| 0x70 | FNORMD |
| 0x71 | FRINTD |
| 0x74 | FMOV64.NF |
| 0x75 | IMOV64.NF |
| 0x76 | FMOV64.F |
| 0x77 | IMOV64.F |
| 0x78 | UMOV64 |
| 0x79 | MOVO64 |
| 0x7a | EXTRE64 |
| 0x7b | EXTRHI |
| 0x7c | FABSD |
| 0x7d | FNEGD |
| 0x7e | NOT64 |
| 0x7f | SXTD32 |

## New 1-src extended opcodes

| **Subop** | **Instruction** |
| --- | --- |
| 0x00 | SENCD16X1 |
| 0x01 | SENCD16X2 |
| 0x02 | SENCD16X4 |
| 0x03 | SENCD32X1 |
| 0x04 | SENCD8X1 |
| 0x05 | SENCD8X2 |
| 0x06 | SENCD8X4 |
| 0x07 | SENCD64X1 |
|  |  |
|  |  |

## New 2-source opcodes

**Table 12: New 2src instruction subop encodings**
| **Subop** | **Instruction** |
| --- | --- |
| 0x0a | FMULHS |
| 0x0b | FMULSSH |
| 0x14 | FADDSSH |
| 0x1c | FSUBHS |
| 0x1d | FSUBSH |
| 0x1e | FSUBRHS |
| 0x1f | FSUBRSH |
|  |  |
|  |  |
|  |  |
|  |  |
| 0x30 | FDP8.44/FDP8H.44 |
| 0x31 | FDP8S.44 |
| 0x32 | FPD8.54/FDP8H.54 |
| 0x33 | FDP8S. |
| 0x34 | FDP8.45/FDP8H.45 |
| 0x35 | FDP8S. |
| 0x36 | FDP8.55/FDP8H.55 |
| 0x37 | FDP8S.55 |
| 0x38 | FDPSH |
| 0x39 | FDPHS |
| 0x3c | FDP48H.4 |
| 0x3d | FDP48S.4 |
| 0x3e | FDP48H.5 |
| 0x3f | FDP48S.5 |
| 0x48 | ADD64.NF |
| 0x49 | SUB64.NF |
| 0x4a | ADD64.F |
| 0x4b | SUB64.F |
| 0x4c | ADDC64.NF |
| 0x4d | SUBC64.NF |
| 0x4e | ADDC64.F |
| 0x4f | SUBC64.F |
| 0x72 | MERGE8 |
| 0x73 | DMERGE32X1 |
| 0x77 | DMERGE64X1 |
| 0x7c | MODINC16 |
| 0x7e | MODINC16.F |
| 0x96 | LT64 |
| 0x97 | LTE64 |
| 0x9c | LTU64 |
| 0x9d | LTEU64 |
| 0x9e | EQ64 |
| 0xac | IDIVU16 |
| 0xc0-0xc1 | SAR32.NF |
| 0xc2-0xc3 | SAR32.F |
| 0xc8-0xc9 | SLR32.NF |
| 0xca-0xcb | SLR32.F |
| 0xcc-0xcd | SLL32.NF |
| 0xce-0xcf | SLL32.F |
| 0xd0 | SMERGE16X1 |
| 0xd1 | SMERGE16X2 |
| 0xd2 | SMERGE16X4 |
| 0xd3 | SMERGE32X1 |
| 0xd4 | SMERGE8X1 |
| 0xd5 | SMERGE8X2 |
| 0xd6 | SMERGE8X4 |
| 0xd7 | SMERGE64X1 |

## New 2src extended opcodes

**Table 12: New 2-src extended opcodes**
| **Subop** | **Instruction** |
| --- | --- |
| 0x00 | FDIVSD.NF |
| 0x01 | FCPXSD.NF |
| 0x02 | FDIVSD.F |
| 0x03 | FCPXSD.F |
| 0x04 | FSCALED |
| 0x05 | FMULD |
| 0x06 | FADDD |
| 0x07 | FSUBD |
| 0x0a | IMUL32 |
| 0x0b | IMUL32UD |
| 0x10 | FMAXD.NF |
| 0x11 | FMIND.NF |
| 0x12 | FMAXD.F |
| 0x13 | FMIND.F |
| 0x14 | SELECT64 |
| 0x15 | FCPSD |
| 0x20 | FEQD |
| 0x21 | FEQUD |
| 0x22 | FLTD |
| 0x23 | FLTUD |
| 0x24 | FLTEQD |
| 0x25 | FLTEQUD |
| 0x26 | FUND |
| 0x28 | SUB16.Z |
| 0x29 | SUB32.Z |
| 0x2a | SUB16.N |
| 0x2b | SUB32.N |
| 0x2d | SUB64.Z |
| 0x2f | SUB64.N |
| 0x30 | AND64 |
| 0x31 | OR64 |
| 0x32 | XOR64 |
| 0x33 | ANDN64 |
| 0x34 | MERGE64 |
| 0x35 | DEPE64 |

## New 1srcdr opcodes

**Table 12: New 1srcdr opcodes**
| **Subop** | **Instruction** |
| --- | --- |
| 0x04 | LDDMAD |
|  |  |
| 0x2e | LDCFG64 |
| 0x2f | LDCFG128 |
| 0x30 | LD64 |
| 0x31 | LD16RP |
| 0x34, 0x35 | LD16XTD |
| 0x36 | LD32XTD |
| 0x38, 0x39 | LD16.Z |
| 0x3a, 0x3b | LD16.N |
| 0x3c | LD32.Z |
| 0x3d | LD64.Z |
| 0x3e | LD32.N |
| 0x3f | LD64.N |

## New 1srcsr opcodes

**Table 12: New 1srcsr opcodes**
| **Subop** | **Instruction** |
| --- | --- |
| 0x9 | ST64 |
| 0x10 | STS0DSA |
| 0x11 | STS1DSA |
| 0x12 | STDDSA |

## 5-bit immediate

The 32-bit shift instructions (SAR32, SLL32, SLR32, DEP32, EXTR32) support 5-bit immediate operands.  DEP32 and EXTR32 have dedicated encodings shown in .  The “p” bit is used to extend the pos\_src immediate in DEP32 instructions and is used to extend the src1 immediate in EXTR32 instructions.

The SAR32, SLL32, and SLR32 instructions use the lsb of the opcode as bit 4 of a 5-bit immediate.  (All of these instructions take up two opcode slots.)

## Two source imm12 instructions

Heisenberg introduces a new 2src imm12 instruction format for a selected set of the 2src integer instructions.  These instructions work the same as their 2src counterpart except that the src1 operand is always a 12-bit immediate.  Some of the extra immediate bits come from the destination and destination-type register field.  The destination and type for the compare instructions is implicitly:

- Destination type is FLAGS
- Destination predicate is P0
- Single predicate write
- And/or type is AND

The implicit destination and type all other 2src imm12 instructions is same-as-src0.  Unlike the explicitly coded same-as-src0 used by other instructions, which is limited to \[s0ds\] types, src0 may be a GPR or a \[s0ds\] operand.

IDIVU16, IMUL16UD, IMUL16SD, and IMUL32UD have different operand sizes for src0 and destination and must use a GPR src0 type.  They may **not** use a \[s0ds\] src0 type

Assembly syntax for 2src imm12 ops is unchanged from the normal 2src operand instructions.  The assembler will automatically use the correct encoding type for the operands.

The subop field encodes the following instructions:

**Table 12: 2src imm12 subop encodings**
| **Subop** | **Instruction** | **Subop** | **Instruction** | **Subop** | **Instruction** | **Subop** | **Instruction** |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0x00 | AND16 | 0x10 | ADD16.NF | 0x20 | EQ16 | 0x30 | ADDSU16.NF |
| 0x01 | AND32 | 0x11 | ADD32.NF | 0x21 | EQ32 | 0x31 | - |
| 0x02 | OR16 | 0x12 | ADD16.F | 0x22 | LT16 | 0x32 | ADDSU16.F |
| 0x03 | OR32 | 0x13 | ADD32.F | 0x23 | LT32 | 0x33 | - |
| 0x04 | XOR16 | 0x14 | SUB16.NF | 0x24 | LTE16 | 0x34 | SUBSU16.NF |
| 0x05 | XOR32 | 0x15 | SUB32.NF | 0x25 | LTE32 | 0x35 | - |
| 0x06 | ANDN16 | 0x16 | SUB16.F | 0x26 | LT64 | 0x36 | SUBSU16.F |
| 0x07 | ANDN32 | 0x17 | SUB32.F | 0x27 | LTE64 | 0x37 | - |
| 0x08 | IDIVU16 | 0x18 | ADD64.NF | 0x28 | LTU16 | 0x38 | ADDSS16.NF |
| 0x09 | MODINC16.F | 0x19 | SUB64.NF | 0x29 | LTU32 | 0x39 | - |
| 0x0a | IMUL32 | 0x1a | ADD64.F | 0x2a | LTEU16 | 0x3a | ADDSS16.F |
| 0x0b | IMUL32UD | 0x1b | SUB64.F | 0x2b | LTEU32 | 0x3b | - |
| 0x0c | IMUL16 | 0x1c | AND64 | 0x2c | LTU64 | 0x3c | SUBSS16.NF |
| 0x0d | IMUL16UD | 0x1d | OR64 | 0x2d | LTEU64 | 0x3d | - |
| 0x0e | IMUL11 | 0x1e | XOR64 | 0x2e | EQ64 | 0x3e | SUBSS16.F |
| 0x0f | IMUL16SD | 0x1f | ANDN64 | 0x2f | - | 0x3f | - |

# Instructions

## ACTVT – Activate task

**CASM assembler syntax:**  Single source operand

actvt \<src16\>

**Encoding:** 1src0/1src1

**Immediate encoding:**** **Integer

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions:**

Destination type must be \<None\>.

If src is from DSR, the length must be 1 or the DSR must be in single-step mode.

A bug in Schrodinger requires bit 13 of the instruction to be set if \<src16\> is a DSR operand.  This will allow all src1 DSRs to work, but only SRC0 DSRs 2, 3, 6, 7, 10, 11, 14, 15.  This does not apply to Heisenberg.

**Effect on flags:** None

**Description:**

Activates a task or DMA thread identified by the 6 lsbs of the source operand.  Values 8-30 are tasks 8-30.  Values 32-35 are RX DMA threads 0-3.  Values 40-43 are TX DMA threads 0-3.  Other values have no effect.  

Operands other than immediate will incur a pipeline stall of three cycles while the task/DMA thread id is determined.

On Schrodinger, if a DSR operand is used, any activate-on-terminate side effects will NOT take place.  This does not apply to Heisenberg.

If a DSR operand is used for src1 and a DMA thread is being activated, any activate-on-terminate side effect from the DSR operand which activates a DMA thread is ignored. 

## ADD64 – 64-bit integer add

**CASM assembler syntax:****  **Two source, optional flag destination, non-flag consuming

\[pred\] add64.nf \<dst64\> = \<src0\_64\>, \<src1\_64\>

add64 \<dst64\>  = \<src0\_64\>, \<src1\_64\>

**Encoding:** 2src, 2src-imm12

**Immediate encoding:**** **Integer

**SIMD exec****u****tion:** SIMD-2

**Encoding restrictions:** None

**Effect on flags:** flag is set to Carry out.

**Description:**

```text
{flag, dst} = src0 + src1
// Note: See section Error! Reference source not found. for additional syntax options to control flag behavior. The default
// syntax uses “unconditional-true” for source flag, AND-mode, and p0 as dest flag.
if (flag_setting) {
	if (AND_type) {
	    pdst0 = psrc & flag
	} else {
	    pdst0 = psrc | flag
	}
	if (dual_destination) {
     if (AND type)
        pdst1 = psrc & !flag
     else
        pdst1 = psrc | !flag
   }
}

```

Both source operands and the destination are integers.

## ADDC64 – 64-bit integer add with carry

**CASM assembler syntax:****  **Two source, flag source, optional flag destination

addc64\[.nf\] \<dst64\> = \<src0\_64\>, \<src1\_64\> \[, \<psrc\>\]

**Encoding:** 2src

**Immediate encoding:**** **Integer

**SIMD exec****u****tion:** SIMD-2

**Encoding restrictions:**** **None

**Effect on flags:** flag is set to carry-out.

**Description:****	**

```text
{flag, dst} = src0 + src1 + src_flag
// Note: See section Error! Reference source not found. for additional syntax options to control flag behavior. The default
// syntax uses p0 for source flag, and p0 as dest flag.
if (flag_setting) {
	pdst0 = flag
	if (dual_destination) {
     pdst1 = !flag
   }
}

```

Both source operands and the destination are integers.

## AND64 – 64-bit bitwise AND

**CASM assembler syntax:****  **Two source, no flag operands

\[pred\] and64 \<dst64\> = \<src0\_64\>, \<src1\_64\>

**Encoding:** 2src, 2src-imm12

**Immediate encoding:** integer

**SIMD exec****u****tion:** SIMD-2

**Encoding restrictions:** None

**Effect on flags:** None

**Description:**

```text
dst = src0 & src1
```

All three operands are 64-bit integer operands

<br>

## ANDN64 – 64 bit bitwise and-not

**CASM assembler syntax:****  **Two source, no flag operands

\[pred\] andn64 \<dst64\> = \<src0\_64\>, \<src1\_64\>

**Encoding:** 2src, 2src-imm12

**Immediate encoding:** integer

**SIMD exec****u****tion:** SIMD-2

**Encoding restrictions:** None

**Effect on flags:** None

**Description:**

```text
dst = src0 & ~src1
```

All three operands are 64-bit bit integer operands

<br>

## BLK – Block task or thread from execution eligibility

**CASM assembler syntax:****  **Single source operand

\[pred\] blk \<src16\>

**Encoding:** 1src0/1src1

**Immediate encoding:** Integer

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions:**

Destination type must be \<None\>.

If src is from DSR, the length must be 1 or the DSR must be in single-step mode.

A bug in Schrodinger requires bit 13 of the instruction to be set if \<src16\> is a DSR operand.  This will allow all src1 DSRs to work, but only SRC0 DSRs 2, 3, 6, 7, 10, 11, 14, 15.  This does not apply to Heisenberg.

**Effect on flags:** None

**Description:**

Blocks task or thread identified by the 6 lsbs of the source operand.  Values 0-7 are for tasks started from the input queues.  Values 8-30 are for self-activated tasks. Values 32-35 are RX DMA threads.  Values 40-43 are TX DMA treads.  Values 48-59 are used to block microthreads 0-11.  Other values are ignored.

Operands other than immediate will incur a pipeline stall of three cycles while the task id is determined.

On Schrodinger, if a DSR operand is used, any unblock-on-terminate side effects will NOT take place.  This does not apply to Heisenberg.

|  |  |  |
| --- | --- | --- |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |
|  |  |  |

For BTPZ8 transpose, the diagrams below can be interpreted as follows:

- Each box represents one 8-bit word.
- The source operand is represented by the upper left corner of each box where the capital letter represents the 16-word block and the lower-case letter represents the 16-bit word within that block, and “l” or “h” represents the low or high byte within the 16-bit word.   For example, Bch represents the upper byte (from “h”) of the 3rd word (from “c”) of the 2nd 16-word block (from “B”)
- Block transposes are broken up into a number of phases where the number of phases is equal to the number of 16-bit words in a block divided by 16.
- Colors of the top-left are matched to the phase in which the data is READ.  Note in some cases, the data read is not always part of the same contiguous 16-word row.  Red is phase 0, Green phase 1, Magenta phase 2, blue phase 3, yellow phase 4, white-on-black phase 5, cyan phase 6 and black-on-white phase 7.
- The destination operand is represented by the lower right corner of the box  where the capital letter represents the 16-word 16-bit block, the number represents the 32-bit word within the 16-word 16-bit block, and W/X/Y/Z represents which byte within the 32-bit word with “W” being the low byte and “Z” the high byte. For example B2X means the second block of 16-bit words (B), the second byte (X) of the second 32-bit word within the block (2).
- Colors of the destination text are mapped to the phase in which the data is written.  This is NOT necessarily the same phase in which it was read.
- Whenever a phase writes data from two different read phases, execution of the two phases is treated as an atomic operation by the hardware; no microthreads will be scheduled between those two phases.
- The middle line is the internal bus ID used for the destination and is not particularly relevant outside of the hardware implementation.

The text showing each phase of operations can be interpreted as follows:

- Phase number indicates the **write** cycle.
- Writes always happen 32-bits at a time, the width of the physical memory.
- Each line represents one 32-bit chunk.  On the left are the two source words and on the right are the two destination words
- Lower-case letters to the right are internal bus ids and are not generally useful outside of hardware implementation.

## CPSDS/CPDDS/CPSDSA/CPDDSA – DSR copy

**CASM assembler syntax:  **

\[pred\] mov64 \<dst\_s0ds\> = \<src\_s0ds\>

\[pred\] mov64 \<dst\_s1ds\> = \<src\_s1ds\>

\[pred\] mov64 \<dst\_dds\> = \<src\_dds\>

\[pred\] mov64 \<dst\_dds\> = \<src\_s0ds\>

\[pred\] mov64 \<dst\_dds\> = \<src\_s1ds\>

\[pred\] mov64 \<dst\_dds\>, \<dst\_s0ds\> = \<src\_dds\>, \<src\_s0ds\>

\[pred\] mov64 \<dst\_dds\>, \<dst\_s1ds\> = \<src\_dds\>, \<src\_s1ds\>

\[pred\] cpdsa \<dst\_s0ds\> = \<src\_s0ds\>

\[pred\] cpdsa \<dst\_s1ds|SP\> = \<src\_s1ds|SP\>

\[pred\] cpdsa \<dst\_dds\> = \<src\_dds|SP\>

\[pred\] cpdsa \<dst\_dds\> = \<src\_s0ds\>

\[pred\] cpdsa \<dst\_dds\> = \<src\_s1ds\>

\[pred\] cpdsa \<dst\_dds\>, \<dst\_s0ds\> = \<src\_dds\>, \<src\_s0ds\>

\[pred\] cpdsa \<dst\_dds\>, \<dst\_s1ds\> = \<src\_dds|SP\>, \<src\_s1ds|SP\>

**Encoding:** 1src0/1src1

**Immediate encoding:** N/A

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions:**

Encodings:

- mov64/cpdsa \<dst\_s0ds\> = \<src\_s0ds\>
  - Subopcode is CPSDS/CPSDSA
  - Op type is 1src0
  - dst\_t must be NONE
  - src0\_t must be DSR
  - source ID is encoded in src0\_id field.
  - destination ID is encoded in instruction bits 9:6 (same as src1\_id field)
- mov64/cpdsa \<dst\_s1ds|SP\> = \<src\_s1ds|SP\>
  - Subopcode is CPSDS/CPSDSA
  - Op type is 1src1
  - dst\_t must be NONE for DSR destination or SP for SP destination.
  - src1\_t must be DSR or SP\[0\].  Note: Do NOT use SP,  indexed SP with index 0.
  - source ID is encoded in src1\_id field.
  - destination ID for DSR destination is encoded in instruction bits 15:12 (same as src0\_id field)
- mov64/cpdsa \<dst\_dds\> = \<src\_dds|SP\>
  - Subopcode is CPDDS/CPDDSA
  - Op type is 1src1
  - dst\_t must be DSR for DDSR source or SP\[0\].  Note: Do NOT use SP, use indexed SP with index 0.
  - src1\_t must be IMM
  - source ID is encoded in dest\_id field.
  - destination ID is encoded in instruction bits 15:12 (same as src0\_id field)
- mov64/cpdsa \<dst\_dds\> = \<src\_s0ds\>
  - Subopcode is CPDDS/CPDDSA
  - Op type is 1src0
  - dst\_t must be SAME-AS-DS0
  - src0\_t must be DSR
  - source ID is encoded in src0\_id field.
  - destination ID is encoded in instruction bits 9:6 (same as src1\_id field)
- mov64/cpdsa \<dst\_dds\> = \<src\_s1ds\>
  - Subopcode is CPDDS/CPDDSA
  - Op type is 1src1
  - dst\_t must be SAME-AS-DS1
  - src1\_t must be DSR
  - source ID is encoded in src1\_id field.
  - destination ID is encoded in instruction bits 15:12 (same as src0\_id field)
- mov64/cpdsa \<dst\_dds\>, \<dst\_s0ds\> = \<src\_dds\>, \<src\_s0ds\>
  - dst\_dds and dst\_s0ds must have the same ID.  (e.g. dds4 and s0ds4 is ok, but dds4 and s0ds5 is not). The two source DSRs are **not** required to share an ID.
  - Subopcode is CPDDS/CPDDSA
  - Op type is 1src0
  - dst\_t must be DSR
  - src0\_t must be DSR
  - src\_dds is encoded in dest\_id field.
  - Src\_s0ds is encoded in src0\_id field
  - destination IDs for both dst\_dds and ds\_s0ds are encoded in instruction bits 9:6 (same as src1\_id field)
- mov64/cpdsa \<dst\_dds\>, \<dst\_s1ds\> = \<src\_dds|SP\>, \<src\_s1ds|SP\>
  - dst\_dds and dst\_s1ds must have the same ID.  (e.g. dds4 and s1ds4 is ok, but dds4 and s1ds5 is not). The two source DSRs are **not** required to share an ID.
  - Subopcode is CPDDS/CPDDSA
  - Op type is 1src1
  - dst\_t must be DSR or SP\[0\].  Note: Do NOT use SP, use indexed SP with index 0.
  - src1\_t must be DSR or SP\[0\].  Note: Do NOT use SP,  indexed SP with index 0.
  - src\_dds is encoded in dest\_id field.
  - src\_s1ds is encoded in src1\_id field
  - destination IDs for both dst\_dds and ds\_s1ds are encoded in instruction bits 15:12 (same as src0\_id field)

**Effect on flags: **

None

**Architecture specific behavior changes:**

On Schrodenberg, the CPD\*A forms of the instruction copy bits :60 in addition to bits 31:16.

**Description:**

The source DSR register (or registers) is read and copied into the destination DSR (or DSRs). The CPD\*A forms copy only bits 63:60 and 31:16 of the DSR, which hold the address field for memory DSRs.  These instructions are higher performance than reading DSRs from memory; the DSRs written by this instruction can be immediately reused in the next instruction with no penalty; a load-ds instruction requires three cycles between execution and use of its DSR.

Hardware does **not **check for write-after-write conflicts where the first instruction is a LD\*DS instruction or a memory-mapped write to the DSR register file and the second is a Copy DSR instruction both of which write the same DSR.  In order to guarantee correct execution, there must be at least two “safe” (see section **Error! Reference source not found.**) instructions between the ldds/memory-mapped write and the cpds instruction.

CPSDS/CPDDS/CPSDSA/CPDDSA instructions cannot be depended on to provide required spacing between operations.  See Section **Error! Reference source not found.**.

## CTERM – Conditional terminate

**CASM assembler syntax:****  **No operand

\[pred\] cterm\[.pt|.pnt\]

**Encoding:** 1src1

**Immediate encoding:** Integer

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions:**

Destination type should be NONE or NONE\_1, depending on the static prediction.  Use NONE for predicted-not-terminated (.pnt), or NONE\_1 for predicted-terminated (.pt).

Source type should be immediate.  The value of the immediate is ignored.

The instruction can be encoded with an unconditionally true predicate (0b011) or with a “.term” completer (0b111).  In either case, the instruction behaves the same as a nop.term.  (TODO – should we have a “term” casm syntax that does exactly this?)

**Effect on flags:** None

**Description:**

Conditionally terminate.  If the predicate is true, the task terminates.  If false, it continues running.  A static prediction can be specified using the “.pt” (predicted terminate) or “.pnt” (predicted not-terminate) completers.  There is no functional difference the two, but a correct prediction will result in better performance.  If no prediction is specified, “.pnt” is the default prediction.

If no predicate is supplied, p0 is used by default.

## DEP16 – Deposit bitfield into 16-bit register

**CASM assembler syntax:**  Deposit

\[pred\] dep16 \<src0\_16\> = \<src0\_16\>, \<src1\_16\>, \<pos\_src\>, len4

\[pred\] dep16 \<src0\_16\> = 0, \<src1\_16\>, \<pos\_src\>, len4

With src0/src1 operand swapping, the following is allowable:

\[pred\] dep16 \<src0\_16\> = \<src1\_16\>, \<src0\_16\>, \<pos\_src\>, len4

\[pred\] dep16 \<src0\_16\> = \<src1\_16\>, 0, \<pos\_src\>, len4         \<\<- This is new to Heisenberg.

**Encoding:** dep (modified version of 2src)

**Immediate encoding:** integer

**SIMD exec****u****tion:** SIMD-4

**Encoding restrictions: **

The encoding for the dep16 instruction is unique and does not follow many of the conventions that the rest of the instruction set does.  In particular:

- The destination operand is encoded in the src0 operand field and is the same as the src0 operand except in the special case of src0=0, which is encoded by setting the Z bit in the instruction.
- The pos\_src operand is encoded where the destination operand is usually encoded.  It can be a GPR or a 4-bit immediate, determined by the “P” bit in the instruction.  (P=1 means immediate; P=0 means GPR). When it is immediate, range is 0-15.
- The src0 operand must be a GPR or a memory DSR; it may not be a fabric vector or an operand-address-mode DSR. FIFOs are not allowed for the destination operand, even if src0 is zero.
- The “Z” bit (zero src0 operand) should not be set when operand swapping is used; set src1 to be immediate value 0 if a zero operand is required in this case. Operand swapping in this case is allowed in Heisenberg.
- The len4 operand is immediate and has range 1-16.  16 is encoded as 0 in the instruction.

**Effect on flags: **

None

**Description:**

```text
length = (len4 == 0) ? 16 : len4
mask = (1 << length) – 1
dep_val = (src1 & mask) << pos_src[3:0]
dst = (src0 & ~(mask << pos_src[3:0])) | dep_val
```

 The deposit instruction deposits a bit field of length len4 from the lsbs of src1 into operand src0 starting at the position specified by pos\_src\[3:0\].

## DEP32 – Deposit bitfield into 32-bit register

**CASM assembler syntax:**  Deposit

\[pred\] dep32 \<src0\_32\> = \<src0\_32\>, \<src1\_32\>, \<pos\_src16\>, len5

\[pred\] dep32 \<src0\_32\> = 0, \<src1\_32\>, \<pos\_src16\>, len5

With src0/src1 operand swapping, the following is allowable:

\[pred\] dep32 \<src0\_32\> = \<src1\_32\>, \<src0\_32\>, \<pos\_src16\>, len5

\[pred\] dep32 \<src0\_32\> = \<src1\_32\>, 0, \<pos\_src16\>, len5

**Encoding:** dep32 (modified version of extended 2src)

**Immediate encoding:** integer

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

The encoding for the dep16 instruction is unique and does not follow many of the conventions that the rest of the instruction set does.  In particular:

- The destination operand is encoded in the src0 operand field and is the same as the src0 operand except in the special case of src0=0, which is encoded by setting the Z bit in the instruction.
- The pos\_src operand is encoded where the destination operand is usually encoded.  It can be a GPR or a 5-bit immediate, determined by the “P” bit in the instruction.  Range is 0-31.
- When using an immediate value for pos\_src, the immediate is 5 bits and the msb comes from bit 23 of the instruction (part of the 2src opcode field).
- The src0 operand must be a GPR or a memory DSR; it may not be a fabric vector or an operand-address-mode DSR. FIFOs are not allowed for the destination operand, even if src0 is zero.

The len5 operand is immediate and has range 1-32.  32 is encoded as 0 in the instruction.

**Effect on flags: **

None

**Description:**

```text
length = (len5 == 0) ? 32 : len5
mask = (1 << length) – 1
dep_val = (src1 & mask) << pos_src[4:0]
dst = (src0 & ~(mask << pos_src[4:0])) | dep_val
```

 The deposit instruction deposits a bit field of length len5 from the lsbs of src1 into operand src0 starting at the position specified by pos\_src\[4:0\].

<br>

## DEPE64 – Deposit exponent into double precision floating point operand

**CASM assembler syntax:****  **Two source, no flag operands

	\[pred\] depe64 \<dst64\> = \<src0\_64\>, \<src1\_16\>

**Encoding:** 2src

**Immediate encoding:** If src0 and src1 are swapped, floating point; otherwise, integer.

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

None.

**Effect on flags: **

None

**Description:**

```text
Dst64 = {src0[63], src1[10:0], src0[51:0]}
```

The destination is formed by depositing the 11 lsbs of the src1 operand into the double-precision exponent field of the src0 operand.

## DMERGE32X1 – Encode dense data and merge index for 32x1 data format

**CASM assembler syntax:  **

	\[pred\] dmerge32x1 \[ddsr\] = \<src0\_16\>, \<src1\_32\>

**Encoding:**** **2src

**Immediate encoding:** Floating point when no src0/src1 swap.  Integer if src0/src1 swap.

**SIMD exec****u****tion:** SIMD-2

**Encoding restrictions: **

Destination must be a 1-D or multi-D fabric vector.  The fabric vector destination DSR operand may not set ctrl.  Sideband advance or sideband reset can be set by the destination DSR operand only when not used in conjunction with a transmit state machine.

The destination size is considered to be 16 bits for purposes of decoding the overlaid index/ctrl bits in the output fabric DSR when the SIMD-control bit is set to SIMD-one.

**Effect on flags: **

None

**Description:**

This instruction is similar to SMERGE32X1, but zero data is not discarded.

This instruction can either be used in conjunction with the transmit state machine operating in 32x1 sparse sw-indexed mode, or can be used without a transmit state machine.  

src0 followed by src1 are pushed to the output queue.  In the case where the instruction is used in conjunction with a transmit state machine, the first word’s metadata {ctrl, sb\_adv, sb\_rst} is set to {0, 1, 1}, which is the number of valid words in the data group (all SMERGE/DMERGE instructions use this convention.)  

When not used with the transmit state machine, no metadata is added, though any sideband advance/reset metadata from the DSR destination operand will be passed through unchanged.

 Marking of the word count using ctrl/sb\_adv/sb\_rst  is not externally visible unless the output queue contents are read out for debug.

## DMERGE64X1– Encode dense data and merge index for 64x1 data format

**CASM assembler syntax:  **

	\[pred\] dmerge64x1 \[ddsr\] = \<src0\_16\>, \<src1\_64\>

**Encoding:**** **2src

**Immediate encoding:** Floating point when no src0/src1 swap.  Integer if src0/src1 swap.

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

Destination must be a 1-D or multi-D fabric vector.  The fabric vector destination DSR operand may not set ctrl.  Sideband advance or sideband reset can be set by the destination DSR operand only when not used in conjunction with a transmit state machine.

The destination size is considered to be 16 bits for purposes of decoding the overlaid index/ctrl bits in the output fabric DSR when the SIMD-control bit is set to SIMD-one.

**Effect on flags: **

None

**Description:**

This instruction is similar to SMERGE64X1, but zero data is not discarded.

This instruction can either be used in conjunction with the transmit state machine operating in 64x1 sparse sw-indexed mode, or can be used without a transmit state machine.  

src0 followed by src1 are pushed to the output queue.  In the case where the instruction is used in conjunction with a transmit state machine, the first word’s metadata {ctrl, sb\_adv, sb\_rst} is set to {1, 0, 1}, which is the number of valid words in the data group (all SMERGE/DMERGE instructions use this convention.)  

When not used with the transmit state machine, no metadata is added, though any sideband advance/reset metadata from the DSR destination operand will be passed through unchanged

 Marking of the word count using ctrl/sb\_adv/sb\_rst  is not externally visible unless the output queue contents are read out for debug.

## EQ16/EQ32 – 16/32-bit integer compare for equality

**CASM assembler syntax: **Compare

eq16 \<src0\_16\>, \<src1\_16\>

eq16  \<dst16\> = \<src0\_16\>, \<src1\_16\>

eq16\[.and|.or\] \<pdst\> = \<src0\_16\>, \<src1\_16\>, \<psrc\> 

eq32 \<src0\_32\>, \<src1\_32\>

eq32 \<dst32\> = \<src0\_32\>, \<src1\_32\>

eq32\[.and|.or\] \<pdst\> = \<src0\_32\>, \<src1\_32\>, \<psrc\>

**Encoding:** 2src

**Immediate encoding:** Integer

**SIMD exec****u****tion:** SIMD-8 (EQ16); SIMD-4 (EQ32)

**Encoding restrictions:** None

**Effect on flags: **

	Flags set to result of compare

**Description:**

```text
cmp_res = (src0 == src1)
if (AND type)
    res_flag = psrc & cmp_res
else
    res_flag = psrc | cmp_res 
if ((arch == Schrodinger) && dest_vld && dest_is_fabric){
	 // for Schrodinger only, hardware indexed transmit state machine.  See Section Error! Reference source not found. and Error! Reference source not found..
    dest = src0;
    fab_ctrl = res_flag;  // For 32-bit, both halfwords are marked ctrl.
} else if (dest_vld) {
    if (EQ16)
		dest = res_flag ? 0xffff : 0;
	  Else
		dest = res_flag ? 0xffffffff : 0
} else {
    pdst0 = res_flag
    If (dual_destination) {
         if (AND type)
            pdst1 = psrc & !cmp_res
         else
            pdst1 = psrc | !cmp_res
     }
}     
```

This is an integer compare operation.  FEQH/FEQS should be used for floating point compare which differ in zero and NaN handling.

Scalar operations set and use C-flags. Vector operations set and use V-flags.

## EQ64 – 64-bit integer compare for equality

**CASM assembler syntax: **Compare

eq64 \<src0\_64\>, \<src1\_64\>

eq64  \<dst16\> = \<src0\_64\>, \<src1\_64\>

eq64\[.and|.or\] \<pdst\> = \<src0\_64\>, \<src1\_64\>, \<psrc\> 

**Encoding:** 2src, 2src-imm12

**Immediate encoding:** Integer

**SIMD exec****u****tion:** SIMD-2

**Encoding restrictions:** None

**Effect on flags: **

	Flags set to result of compare

**Description:**

```text
cmp_res = (src0 == src1)
if (AND type)
    res_flag = psrc & cmp_res
else
    res_flag = psrc | cmp_res 
if (dest_vld) {
	dest = res_flag ? 0xffffffff_ffffffff : 0;
} else {
   pdst0 = res_flag
   if (dual_destination) {
if (AND type)
            pdst1 = psrc & !cmp_res
         else
            pdst1 = psrc | !cmp_res
   }
 }     
```

This is an integer compare operation.  FEQD should be used for floating point compare which differ in zero and NaN handling.

Scalar operations set and use C-flags. Vector operations set and use V-flags.

## EXTR32 – Extract bitfield from 32-bit operand

**CASM assembler syntax:**** **Three source, no flag operands

	\[pred\] extr32 \<dst32\> = \<src0\_32\>, \<src1\_16\>, len5

**Encoding:** extr32 (modified version of 2src extended)

**Immediate encoding:** integer

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

Immediate shift counts are unsigned, with range 0-31.

When using an immediate value for src1, the immediate is 5 bits and the msb comes from bit 23 of the instruction (part of the 2src opcode field).

The len5 operand has range 1-32 with 32 encoded as 0 in the instruction.

**Effect on flags: **

None

**Description:**

```text
Length = (len5 == 0) ? 32 : len4
Mask = (1 << length) - 1
Dst = (src0 >> src1[4:0]) & mask
```

The EXTR32 instruction extracts a bitfield of starting at bit src1\[4:0\] and of length len5 from src0.

<br>

## EXTRE64 – Extract exponent from double precision floating point operand

**CASM assembler syntax:****  **One source, One destination, no flag operands

	\[pred\] extre64 \<dst16\> = \<src64\>

**Encoding:** 1src0/1src1

**Immediate encoding:** floating-point

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

None.

**Effect on flags: **

None

**Description:**

```text
Dst32 = src64[62:52]
```

The exponent field of a double-precision operand is extracted as a zero-extended 16-bit value.  No bias adjustment is done.

## EXTRHI – Extract high 32 bits from a 64-bit operand

**CASM assembler syntax:**** ****  **One source, One destination, no flag operands

	\[pred\] extrhi \<dst32\> = \<src64\>

**Encoding:** 1src0/1src1

**Immediate encoding:** floating point

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

None.

**Effect on flags: **

None

**Description:**

```text
Dst32 = src64[63:32]
```

## FABSD – Double precision floating-point absolute value

**CASM assembler syntax:****  **One source, One destination, no flag operands

\[pred\] fabsd \<dst64\> = \<src64\>

**Encoding:** 1src0/1src1

**Immediate encoding:** Floating point

**SIMD exec****u****tion:** SIMD-2

**Encoding restrictions: **

None

**Effect on flags: **

None

**Description:**

```text
Dst = {1’b0, src[63:0]}

```

Both Destination and Source are 64-bit floating point operands.

<br>

## FADDD – Double precision floating-point add

**CASM assembler syntax: **Two source, no flag operands

\[pred\] faddd \<dst64\> = \<src0\_64\>, \<src1\_64\>

**Encoding:** 2src

**Immediate encoding:** Floating point

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

None

**Effect on flags: **

FP exception flags can be set as a result of this operation.

**Description:**

```text
if (is_denormal(src0_64)) {
	src0_64 = 0; // Sign is retained
	fpsw.denormal_operand_flag = 1
}
if (is_denormal(src1_64)) {
	src1_64 = 0; // Sign is retained
	fpsw.denormal_operand_flag = 1
}
dst_64 = src0_64 + src1_64
if (is_denormal(dst_64)) {
	dst_64 = 0
	fpsw.underflow = 1
	fpsw.inexact = 1
}

```

Both sources and the destination are 64-bit floating-point values.  If Either source operand is denormal, it is converted to a same-signed zero before doing the addition.  The rounding mode is determined by the floating-point control word.  If the result of the operation after rounding is denormal, the result is flushed to zero and the operation is treated as if an underflow had occurred.  Other than the denormal handling, IEEE-754 compliant addition is performed.

## FADDSSH – Floating point add single and convert to half-precision

**CASM assembler syntax: **Two source, no flag operands

\[pred\] faddssh \<dst16\> = \<src0\_32\>, \<src1\_32\>

**Encoding:** 2src

**Immediate encoding:** Floating point

**SIMD exec****u****tion:** SIMD-8

**Encoding restrictions: **

None

**Effect on flags: **

FP exception flags can be set as a result of this operation.

**Description:**

```text
dst_16 = src0_32 + src1_32

```

All three operands are floating point operands.  The rounding mode and format of the destination FP16 operand is determined by the floating point control word.  IEEE-754 compliant addition is performed.

## FCPSD – Double precision floating-point copy sign

**CASM assembler syntax:** Two source, no flag operands

 	\[pred\] fcpsd \<dst64\> = \<src0\_64\>, \<src1\_64\>

**Encoding:** 2src

**Immediate encoding:** Floating point

**SIMD exec****u****tion:** SIMD-2

**Encoding restrictions: **

None

**Effect on flags: **None

**Description:**

```text
dst = {src0[63], src1[62:0]}
```

<br>

## FCPXSD – Double precision floating-point complex function starter

**CASM assembler syntax:  **Two source, optional flag destination

\[pred\] fcpxsd.nf \<dst64\> = \<src0\_64\>, \<src1\_32\>

fcpxsh \<dst64\> = \<src0\_64\>, \<src1\_32\>

**Encoding:** 2src

**Immediate encoding:** integer if no source operand swapping; floating point if operands are swapped

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

None

**Effect on flags: **

Flags set for special cases.  See details below.

FP invalid operation flag may be set.  See details below.

**Description:**

The FCPXSD instruction is a starter instructions for 1-operand complex functions.  This instruction is intended to handle corner case operands in a flexible way.  The following algorithm is used:

```text
src0 should be the function operand
src1 is a 32-bit integer operand and is a table of actions.

if (is_denormal(src0_64)) {
	src0_64 = 0; // sign is retained
	fpsw.denormal_operand_flag = 1
}

if (is_snan(src0))
   type = 0;
else if (is_qnan(src0))
   type = 1;
else if (src0 == +inf)
   type = 2
else if (src0 == -inf)
   type = 3
else if (src0 == +0)
   type = 4
else if (src0 == -0)
   type = 5
else if (src0 > 0)
   type = 6
else
   type = 7

action = (src1 >> (4*type)) & 0xf
switch (action[1:0]) {
case 0:
   invalid_operation = action[3];
   dest_sign = action[2];
   dest(exp,mant) = default_nan;
   flag = 1;
case 1:
   invalid_operation = action[3];
   dest_sign = action[2];
   dest(exp,mant) = 0
   flag = 1;
case 2:
   invalid_operation = action[3];
   dest_sign = action[2];
   dest(exp,mant) = inf
   flag = 1;
case 3:
   invalid_operation = action[3];
   dest = (is_snan_(src0) || is_qnan(src0) || is_inf(src0) || is_zero(src0)) ? 0 :
      (exp(normalize(src0)) - BIAS)  [note -- this is integer format, not FP format]
   flag = 0;
}
if ( invalid_operation &&
     (OR_type || (AND_type && psrc)) ) {
   FPSW.invalid_op = 1
}
// Note: See section Error! Reference source not found. for additional syntax options to control flag behavior. The default
// syntax uses “unconditional-true” for source flag, AND-mode, and p0 as dest flag.
if (flag_setting) {
	if (AND_type) {
	    pdst0 = psrc & flag
	} else {
	    pdst0 = psrc | flag
	}
	if (dual_destination) {
     if (AND type)
        pdst1 = psrc & !flag
     else
        pdst1 = psrc | !flag
   }
}
// Invalid op is signaled only if the source flag is true or the operation is in OR mode.
If (invalid_operation && (!flag_setting || psrc || OR_type)) {
	FPSW.invalid_op = 1
}


```

The src0 operand is categorized into one of 8 classes (+inf, -inf, snan, qnan, +0, -0, positive number, negative number) and then four bits are selected out of the 32-bit src1 operand to determine how the operand should be handled.   There are four possible results that can be returned – NaN, zero, infinity, or the exponent of the normalized source operand.  The first three are intended to be for special cases; the fourth is intended for the normal case.  If flag-update is enabled, and any of the three special cases are selected, the flag bit is set; otherwise it is cleared.

<br>

## FD2S – Double precision to single precision floating-point convert

**CASM assembler syntax:****  **One source, One destination, no flag operands

\[pred\] fd2s \<dst32\> = \<src1\_64\>

**Encoding:** 1src0/1src1

**Immediate encoding:** Floating point

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

None

**Effect on flags: **

Floating point exception flags may be set.

**Description:**

```text

```

The FP64 source operands is converted to FP32 and stored in the dest operands.  If the src1 operand is denormal, it is first converted to a same-signed zero before being converted to FP32.  If the destination is a denormal, it is **not** flushed to zero, even if flush-to-zero mode is enabled in the FPCW.

```text
if (is_denormal(src1_64)) {
	src1_64 = 0; // Sign is retained
	fpsw.denormal_operand_flag = 1
}
Dest = convert-to-single(src1_64)
```

## FD2XP32 – Double precision floating-point to int32 convert

**CASM assembler syntax:**  One source, One destination, no flag operands

	\[pred\] fd2xp32\[rnd\_mode\] \<dst32\> = \<src64\>

**Encoding:** 1src0/1src1

**Immediate encoding:** Floating point

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

If used with a src0 operand, and bit 9 is set, bits 8:6 of the instruction are used as the rounding mode; otherwise, the rounding mode from the FP control word is used.

If used with a src1 operand, and the operand is not an immediate, and bit 15 of the instruction is set, bits 14:12 of the instruction are used as the rounding mode; otherwise the rounding mode from the FP control word is used.  Note that it is not possible to specify the rounding mode with an immediate src1 operand.

SP-indexed src1 or destination operands are not allowed; the rounding mode encoding overlaps with the index encoding.

**Effect on flags: **

Floating point exception flags may be set

**Description:**

The FP64 source operand is converted to a 32-bit signed integer according to the rounding mode specified by the instruction, or by the FPCW If not specified.  In case of overflow or positive NaN source, 0x7fffffff  is returned; in case of underflow or negative NaN source, 0x80000000 is returned.  If the source operand is denormal, it is converted to zero and the denormal operand flag is set.

```text
if (is_denormal(src1_64)) {
	src1_64 = 0; // Sign is retained
	fpsw.denormal_operand_flag = 1
}
if (is_nan(src1_64) && !src1_64.sign) {
	fpsw.invalid_op = 1
	dst = 0x7fffffff
} else if (is_nan(src1_64) && src1_64.sign) {
	fpsw.invalid_op = 1
	dst = 0x80000000
} else {
dst = convert_to_signed_int(src1_64)
if (dst < 0x80000000) {
    fpsw.invalid_op = 1
    dst = 0x80000000
} else if (dst > 0x7fffffff) {
    fpsw.invalid_op = 1
    dst = 0x7fffffff
}
}
```

## FD2XP64 – Double precision floating-point to int64 convert

**CASM assembler syntax:**  One source, One destination, no flag operands

	\[pred\] fd2xp64\[rnd\_mode\] \<dst64\> = \<src64\>

**Encoding:** 1src0/1src1

**Immediate encoding:** Floating point

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

If used with a src0 operand, and bit 9 is set, bits 8:6 of the instruction are used as the rounding mode; otherwise, the rounding mode from the FP control word is used.

If used with a src1 operand, and the operand is not an immediate, and bit 15 of the instruction is set, bits 14:12 of the instruction are used as the rounding mode; otherwise the rounding mode from the FP control word is used.  Note that it is not possible to specify the rounding mode with an immediate src1 operand.

SP-indexed src1 or destination operands are not allowed; the rounding mode encoding overlaps with the index encoding.

**Effect on flags: **

Floating point exception flags may be set

**Description:**

The FP64 source operand is converted to a 64-bit signed integer according to the rounding mode specified by the instruction, or by the FPCW If not specified.  In case of overflow or positive NaN source, 0x7fffffff\_ffffffff is returned; in case of underflow or negative NaN source, 0x80000000\_00000000 is returned.  If the source operand is denormal, it is converted to zero and the denormal operand flag is set.

```text
if (is_denormal(src1_64)) {
	src1_64 = 0; // Sign is retained
	fpsw.denormal_operand_flag = 1
}
if (is_nan(src1_64) && !src1_64.sign) {
	fpsw.invalid_op = 1
	dst = 0x7fffffff_ffffffff
} else if (is_nan(src1_64) && src1_64.sign) {
	fpsw.invalid_op = 1
	dst = 0x80000000_00000000
} else {
dst = convert_to_signed_int(src1_64)
if (dst < 0x80000000_00000000) {
    fpsw.invalid_op = 1
    dst = 0x80000000_00000000
} else if (dst > 0x7fffffff_ffffffff) {
    fpsw.invalid_op = 1
    dst = 0x7fffffff_ffffffff
}
}
```

## FDIVSD – Double precision floating point divide starter

**CASM assembler syntax:  **Two source, optional flag destination

\[pred\] fdivsd.nf \<dst64\> = \<src0\_64\>, \<src1\_64\>

fdivsd \<dst64\> = \<src0\_64\>, \<src1\_64\> 

**Encoding:** 2src

**Immediate encoding:** Floating point

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **None

**Effect on flags: **

Flags set for special cases.  See details below.

FP invalid operation flag and divide-by-zero flags may be set.  See details below.

**Description:**

The FDIVSD instruction is a divide starter instructions for double precision divides.  It is intended to handle most of the corner case operands of a divide instruction.  If either operand is a denormal operand, it is flushed to zero and treated as if it were a zero.  If any operand is zero, NaN, or infinity, the result of the divide is written to the destination and the flag destination is set (if flag update is enabled).  Otherwise, the destination is an integer which is the exponent of src0, normalized minus the exponent of src1, normalized; the flag destination is cleared (if enabled) in this case.

```text
if (is_denormal(src0_64)) {
	src0_64 = 0; // sign is retained
	fpsw.denormal_operand_flag = 1
}
if (is_denormal(src1_64)) {
	src1_64 = 0; // sign is retained
	fpsw.denormal_operand_flag = 1
}
flag = 0; invalid_operation = 0; divide_by_zero = 0;
if is_nan(src0) {
  flag = 1
  if (is_snan(src0) || is_snan(src1))
     invalid_operation = 1
  dest = make_quiet(src0)
} else if is_nan(src1) {
  flag = 1
  if (is_snan(src0) || is_snan(src1))
     invalid_operation = 1
  dest = return make_quiet(src1)
} else if (0/0 || inf/inf) {
  flag = 1
  invalid_operation = 1
  dest = default_qnan
} else if (src1 == 0) {
  flag = 1
  divide_by_zero = 1
  dest = infinity; sign = sign(src1) ^ sign(src0);
} else if (src1 == inf || src0 == 0) {
  flag = 1
  dest = 0; sign = sign(src1) ^ sign(src0);
} else if (src0 == inf) {
  flag = 1
  dest = inf; sign = sign(src1) ^ sign(src0);
} else {
  flag = 0
  dest = exp(src0) - exp(src1)
} 
// Note: See section Error! Reference source not found. for additional syntax options to control flag behavior. The default
// syntax uses “unconditional-true” for source flag, AND-mode, and p0 as dest flag.
if (flag_setting) {
	if (AND_type) {
	    pdst0 = psrc & flag
	} else {
	    pdst0 = psrc | flag
	}
	if (dual_destination) {
     if (AND type)
        pdst1 = psrc & !flag
     else
        pdst1 = psrc | !flag
   }
}
// FP exceptions are signaled only if the source flag is true or the operation is in OR mode.
If (!flag_setting || psrc || OR_type) {
	If (invalid_operation)
	    FPSW.invalid_op = 1
   If (divide_by_zero)
	    FPSW.div_ero = 1
}
```

## FDPH/FDPS/FDPHSFDPSH/FDP8H/FDP8S/FDP48H/FDP48S – Floating point dot product

**CASM assembler syntax:  **Two source, no flag operands

\[pred\] fdph \<dst16\> = \<src0\_16\>, \<src1\_16\>

\[pred\] fdphs \<dst32\> = \<src0\_16\>, \<src1\_16\>

	\[pred\] fdps \<dst32\> = \<src0\_32\>, \<src1\_32\>

	\[pred\] fdpsh \<dst16\> = \<src0\_32\>, \<src1\_32\>

\[pred\] fdp8h.44 \<dst16\> = \<src0\_fp8e4\_pair\>, \<src1\_fp8e4\_pair\>

\[pred\] fdp8h.45 \<dst16\> = \<src0\_fp8e4\_pair\>, \<src1\_fp8e5\_pair\>

\[pred\] fdp8h.54 \<dst16\> = \<src0\_fp8e5\_pair\>, \<src1\_fp8e4\_pair\>

\[pred\] fdp8h.55 \<dst16\> = \<src0\_fp8e5\_pair\>, \<src1\_fp8e5\_pair\>

\[pred\] fdp8s.44 \<dst32\> = \<src0\_fp8e4\_pair\>, \<src1\_fp8e4\_pair\>

\[pred\] fdp8s.45 \<dst32\> = \<src0\_fp8e4\_pair\>, \<src1\_fp8e5\_pair\>

\[pred\] fdp8s.54 \<dst32\> = \<src0\_fp8e5\_pair\>, \<src1\_fp8e4\_pair\>

\[pred\] fdp8s.55 \<dst32\> = \<src0\_fp8e5\_pair\>, \<src1\_fp8e5\_pair\>

\[pred\] fdp48h.4 \<dst16\> = \<src0\_fp8e4\_quad\>, \<src1\_4b\_quad\>

\[pred\] fdp48h.5 \<dst16\> = \<src0\_fp8e5\_quad\>, \<src1\_4b\_quad\>

\[pred\] fdp48s.4 \<dst32\> = \<src0\_fp8e4\_quad\>, \<src1\_4b\_quad\>

\[pred\] fdp48s.5 \<dst32\> = \<src0\_fp8e5\_quad\>, \<src1\_4b\_quad\>

**Encoding:** 2src

**Immediate encoding:** Floating point except fdp48\* without src0/src1 swap which uses a 4-bit unsigned integer format.

In the case of fdp48\* without src0/src1 swap, the 4-bit integer immediate is replicated for all four segments of src1\_4b\_quad.

Immediate operands which are FP8 pairs will have the immediate value replicated for both elements of the pair.

**SIMD exec****u****tion:** 

SIMD-16 (FDPH/FDPHS); SIMD-(FDPS/FDPSH).

SIMD-8 (FDP48H\*), from the perspective that 8 quad operations are performed (32 total operations).

SIMD-16 (FDP8\*), from the perspective that 16 pairs of operations are executed (32 total operations).

 using multilane mode.

**Encoding restrictions: **

\<dst16\>/\<dst32\> are limited to memory-type DSR operands, register indirect, stack-push, and SP-indexed memory.  The memory address of the destination must be main memory.   No dcache, config space, GPR, etc. type destination is allowed.  See below for more information on special considerations for memory-type DSR type destinations.

**Effect on flags: **

Floating point exception flags may be set.

**Description:**

These instructions perform a dot product operation of arbitrary length vectors with up to 8/16/32 products computed and added together per cycle, depending on operand type.

It is not permitted to use a destination DSR in fabric-data-as-address mode (reading from an input queue to obtain the address.)

Vector predicates are ignored for purposes of accumulator writeback, though scalar predicates are not.  

The length of any destination DSR operand is ignored for purposes of determining instruction length; only src0 and src1 (or vslen in vstep mode) are considered.

The following are considered completion conditions which cause memory write for a memory-type destination:

- Resolved vector length counts down to zero, or is initially zero.
- Src1 FIFO empty with term-on-empty, including initial empty FIFO.
- No source DSR operands (length is implicitly 1)

Note that a jump because of src1 FIFO empty will **not** cause a writeback.

When the destination is a FIFO, a FIFO full condition will cause the FIFO action to take place immediately on initial execution.

- FIFO jump – accumulator o operations will execute before the jump is taken.
- FIFO fault – considered non recoverable.  Operation executes normally (overrunning the FIFO), and raises FIFO fault at completion.
- FIFO term-on-full. accumulator is operations will execute.  This is unlikely to be a useful mode of operation.
- FIFO suspend on full -- Instruction is immediately suspended.  No operations will take place until the FIFO becomes non-full.

## FEQH/FEQS/FEQUH/FEQUS – Floating point compare for equality

**CASM assembler syntax:  **Compare

feqh \<src0\_16\>, \<src1\_16\>

feqh \<dst16\> = \<src0\_16\>, \<src1\_16\>

feqh\[.and|.or\] \<pdst\> = \<src0\_16\>, \<src1\_16\>, \<psrc\> 

feqs\<src0\_32\>, \<src1\_32\>

feqs \<dst32\> = \<src0\_32\>, \<src1\_32\>

feqs\[.and|.or\] \<pdst\> = \<src0\_32\>, \<src1\_32\>, \<psrc\> 

fequh \<src0\_16\>, \<src1\_16\>

fequh \<dst16\> = \<src0\_16\>, \<src1\_16\>

fequh\[.and|.or\] \<pdst\> = \<src0\_16\>, \<src1\_16\>, \<psrc\> 

fequs \<src0\_32\>, \<src1\_32\>

fequs \<dst32\> = \<src0\_32\>, \<src1\_32\>

fequs\[.and|.or\] \<pdst\> = \<src0\_32\>, \<src1\_32\>, \<psrc\>

**Encoding:** 2src

**Immediate encoding:** floating point

**SIMD exec****u****tion:** SIMD-8 (FEQH/FEQUH); SIMD-4(FEQS/FEQUS)

**Encoding restrictions: **

None

**Effect on flags: **

	Flags set to result of compare

Floating point invalid operation flag may be set.

**Description:**

```text
res = (src0 == src1) // IEEE Floating point compare.
if (FEQUH OR FEQUS)
   res = res || is_unordered(src0, src1)
if (AND type)
    res = psrc & cmp_res
else
    res = psrc | cmp_res 
if (((arch == Schrodinger) && dest_vld && dest_is_fabric){
	 // for Schrodinger hardware indexed transmit state machine.  See Section Error! Reference source not found. and Error! Reference source not found..
    dest = src0;
    fab_ctrl = flag;  // For 32-bit, both halfwords are marked ctrl.
} else if (dest_vld) {
    if (16-bit)
		Dest = res ? 0xffff : 0;
	  Else
		Dest = res ? 0xffffffff : 0
} else {
    pdst0 = res
    If (dual_destination) {
         if (AND type)
            pdst1 = psrc & !cmp_res
         else
            pdst1 = psrc | !cmp_res
     }
}
if ( ( is_snan(src0) || is_snan(src1) || 
       (!fpcw.fcmp_quiet && (is_qnan(src0)|| is_qnan(src1))) ) &&
     (OR_type || psrc) ) {
    FPSW.invalid_op = 1
}
```

This is a floating point compare operation.  EQ16/EQ32 should be used for integer compares which differ in zero and NaN handling.

## FEQD/FEQUD – Floating point compare for equality

**CASM assembler syntax:  **Compare

feqd \<src0\_64\>, \<src1\_64\>

feqd \<dst64\> = \<src0\_64\>, \<src1\_64\>

feqd\[.and|.or\] \<pdst\> = \<src0\_64\>, \<src1\_64\>, \<psrc\> 

fequd \<src0\_64\>, \<src1\_64\>

fequd \<dst64\> = \<src0\_64\>, \<src1\_64\>

fequd\[.and|.or\] \<pdst\> = \<src0\_64\>, \<src1\_64\>, \<psrc\> 

**Encoding:** 2src

**Immediate encoding:** floating point

**SIMD exec****u****tion:** SIMD-2

**Encoding restrictions: **

None

**Effect on flags: **

	Flags set to result of compare

Floating point invalid operation flag may be set.

**Description:**

```text
res = (src0 == src1) // IEEE Floating point compare.
if (FEQUD)
   res = res || is_unordered(src0, src1)
if (AND type)
    res = psrc & cmp_res
else
    res = psrc | cmp_res 
if (dest_vld) {
    Dest = res ? 0xffffffff_ffffffff : 0
} else {
    pdst0 = res
    If (dual_destination) {
         if (AND type)
            pdst1 = psrc & !cmp_res
         else
            pdst1 = psrc | !cmp_res
     }
}
if ( ( is_snan(src0) || is_snan(src1) || 
       (!fpcw.fcmp_quiet && (is_qnan(src0)|| is_qnan(src1))) ) &&
     (OR_type || psrc) ) {
    FPSW.invalid_op = 1
}
```

This is a floating point compare operation.  EQ64 should be used for integer compares which differ in zero and NaN handling.

## FH28.4/FH28.5 – Convert pair of FP16 to FP 8

**CASM assembler syntax: **1src0/1src1

\[pred\] fh28.4 \<dstfp8e4\_pair\> = \<src\_fp16e6\_pair\>

\[pred\] fh28 .4\<dstfp8e5\_pair\> = \<src\_fp16e6\_pair\>

**Encoding:** 1src0/1src1

**Immediate encoding:** Floating point.  The fp16 immediate is replicated for both elements of the pair.

**SIMD exec****u****tion:** SIMD-

Note: SIMD-16 from the point of view that there are 16 conversion operations.  Since this instruction operates on operand pairs, it is SIMD-8 from an address calculation point of view.

**Encoding restrictions: **

None

**Effect on flags: **

FP exception flags can be set as a result of this operation.

**Description:**

A Pair of 16-bit floating point values in FP16E6 format is converted to a pair of 8-bit floating point values.  The FP16 operand is a pair and is treated as a 32-bit operand from an addressing point of view.  Similarly, the FP8 operand is treated as a 16-bit operand from an addressing point of view.

The Lower 16 bits of the source operand are converted to an FP8 and stored in bits 7:0 of the destination.  The upper 16 bits of the source operand are converted to an FP8 and stored in bits 15:8 of the destination.

The rounding mode is determined by the floating-point control word.    Destination flush-denorm-to-zero mode is not supported by this instruction.

<br>

## FLTEQH/FLTEQS/FLTEQUH/FLTEQUS – Floating point compare for less than or equal

**CASM assembler syntax:  **Compare

flteqh \<src0\_16\>, \<src1\_16\>

flteqh \<dst16\> = \<src0\_16\>, \<src1\_16\>

flteqh\[.and|.or\] \<pdst\> = \<src0\_16\>, \<src1\_16\>, \<psrc\> 

flteqs \<src0\_32\>, \<src1\_32\>

flteqs \<dst32\> = \<src0\_32\>, \<src1\_32\>

flteqs\[.and|.or\] \<pdst\> = \<src0\_32\>, \<src1\_32\>, \<psrc\> 

fltequh \<src0\_16\>, \<src1\_16\>

fltequh \<dst16\> = \<src0\_16\>, \<src1\_16\>

fltequh\[.and|.or\] \<pdst\> = \<src0\_16\>, \<src1\_16\>, \<psrc\> 

fltequs \<src0\_32\>, \<src1\_32\>

fltequs \<dst32\> = \<src0\_32\>, \<src1\_32\>

fltequs\[.and|.or\] \<pdst\> = \<src0\_32\>, \<src1\_32\>, \<psrc\>

**Encoding:** 2src

**Immediate encoding:** floating point

**SIMD exec****u****tion:** SIMD-8 (FLTEQH/FLTEQUH); SIMD-4(FLTEQS/FLTEQUS)

**Encoding restrictions: **

None

**Effect on flags: **

	Flags set to result of compare

Floating point invalid operation flag may be set.

**Description:**

```text
res = (src0 <= src1) // IEEE-754 floating point compare
if (FLTEQUH OR FLTEQUS)
   res = res || is_unordered(src0, src1)
if (AND type)
    res = psrc & cmp_res
else
    res = psrc | cmp_res 
if ((arch == Schordinger) && dest_vld && dest_is_fabric){
	 // for Schrodinger hardware indexed transmit state machine.  See Section Error! Reference source not found. and Error! Reference source not found..
    dest = src0;
    fab_ctrl = flag;  // For 32-bit, both halfwords are marked ctrl.
} else if (dest_vld) {
    if (16-bit)
		Dest = res ? 0xffff : 0;
	  Else
		Dest = res ? 0xffffffff : 0
} else {
    pdst0 = res
    If (dual_destination) {
         if (AND type)
            pdst1 = psrc & !cmp_res
         else
            pdst1 = psrc | !cmp_res
     }
}
If ( ( is_snan(src0) || is_snan(src1) || 
       (!fpcw.fcmp_quiet && (is_qnan(src0)|| is_qnan(src1))) ) &&
     (OR_type || psrc) ) {
    FPSW.invalid_op = 1
}              
```

This is a floating point compare operation.  LTE16/LTE32 should be used for integer compares which differ in zero and NaN handling.

<br>

## FLTEQD/FLTEQUD – Double precision floating point compare for less than or equal

**CASM assembler syntax:  **Compare

flteqd \<src0\_64\>, \<src1\_64\>

flteqd \<dst64\> = \<src0\_64\>, \<src1\_64\>

flteqd\[.and|.or\] \<pdst\> = \<src0\_64\>, \<src1\_64\>, \<psrc\> 

fltequd \<src0\_64\>, \<src1\_64\>

fltequd \<dst64\> = \<src0\_64\>, \<src1\_64\>

fltequd\[.and|.or\] \<pdst\> = \<src0\_64\>, \<src1\_64\>, \<psrc\>

**Encoding:** 2src

**Immediate encoding:** floating point

**SIMD exec****u****tion:** SIMD-2

**Encoding restrictions: **

None

**Effect on flags: **

	Flags set to result of compare

Floating point invalid operation flag may be set.

**Description:**

```text
res = (src0 <= src1) // IEEE-754 floating point compare
if (FLTEQUD)
   res = res || is_unordered(src0, src1)
if (AND type)
    res = psrc & cmp_res
else
    res = psrc | cmp_res 
if (dest_vld) {
    Dest = res ? 0xffffffff_ffffffff : 0;
} else {
    pdst0 = res
    If (dual_destination) {
         if (AND type)
            pdst1 = psrc & !cmp_res
         else
            pdst1 = psrc | !cmp_res
     }
}
If ( ( is_snan(src0) || is_snan(src1) || 
       (!fpcw.fcmp_quiet && (is_qnan(src0)|| is_qnan(src1))) ) &&
     (OR_type || psrc) ) {
    FPSW.invalid_op = 1
}              
```

This is a floating point compare operation.  LTE64 should be used for integer compares which differ in zero and NaN handling.

<br>

## FLTH/FLTS/FLTUH/FLTUS – Floating point compare for less than

**CASM assembler syntax:  **Compare

flth \<src0\_16\>, \<src1\_16\>

flth \<dst16\> = \<src0\_16\>, \<src1\_16\>

flth\[.and|.or\] \<pdst\> = \<src0\_16\>, \<src1\_16\> , \<psrc\>

flts \<src0\_32\>, \<src1\_32\>

flts \<dst32\> = \<src0\_32\>, \<src1\_32\>

flts\[.and|.or\] \<pdst\> = \<src0\_32\>, \<src1\_32\> , \<psrc\>

fltuh \<src0\_16\>, \<src1\_16\>

fltuh \<dst16\> = \<src0\_16\>, \<src1\_16\>

fltuh\[.and|.or\] \<pdst\> = \<src0\_16\>, \<src1\_16\> , \<psrc\>

fltus \<src0\_32\>, \<src1\_32\>

fltus \<dst32\> = \<src0\_32\>, \<src1\_32\>

fltus\[.and|.or\] \<pdst\> = \<src0\_32\>, \<src1\_32\>, \<psrc\>

**Encoding:** 2src

**Immediate encoding:** floating point

**SIMD exec****u****tion:** SIMD-8 (FLTH/FLTUH); SIMD-4(FLTS/FLTUS)

**Encoding restrictions: **

None

**Effect on flags: **

	Flags set to result of compare

Floating point invalid operation flag may be set.

**Description:**

```text
res = (src0 < src1) // IEEE-754 floating point compare
if (FLTUH OR FLTUS)
   res = res || is_unordered(src0, src1)
if (AND type)
    res = psrc & cmp_res
else
    res = psrc | cmp_res 
if ((arch == Schrodinger) && dest_vld && dest_is_fabric){
	 // for Schrodinger hardware indexed transmit state machine.  See Section Error! Reference source not found. and Error! Reference source not found..
    dest = src0;
    fab_ctrl = flag;  // For 32-bit, both halfwords are marked ctrl.
} else if (dest_vld) {
    if (16-bit)
		Dest = res ? 0xffff : 0;
	  Else
		Dest = res ? 0xffffffff : 0
} else {
    pdst0 = res
    If (dual_destination) {
         if (AND type)
            pdst1 = psrc & !cmp_res
         else
            pdst1 = psrc | !cmp_res
     }
} 
If ( ( is_snan(src0) || is_snan(src1) || 
       (!fpcw.fcmp_quiet && (is_qnan(src0)|| is_qnan(src1))) ) &&
     (OR_type || psrc) ) {
    FPSW.invalid_op = 1
}
```

This is a floating point compare operation.  LT16/LT32 should be used for integer compares which differ in zero and NaN handling.

## FLTD/FLTUD – Double Precision Floating point compare for less than

**CASM assembler syntax:  **Compare

fltd \<src0\_64\>, \<src1\_64\>

fltd \<dst64\> = \<src0\_64\>, \<src1\_64\>

fltd\[.and|.or\] \<pdst\> = \<src0\_64\>, \<src1\_64\> , \<psrc\>

fltud \<src0\_64\>, \<src1\_64\>

fltud \<dst64\> = \<src0\_64\>, \<src1\_64\>

fltud\[.and|.or\] \<pdst\> = \<src0\_64\>, \<src1\_64\>, \<psrc\>

**Encoding:** 2src

**Immediate encoding:** floating point

**SIMD exec****u****tion:** SIMD-2

**Encoding restrictions: **

None

**Effect on flags: **

	Flags set to result of compare

Floating point invalid operation flag may be set.

**Description:**

```text
res = (src0 < src1) // IEEE-754 floating point compare
if (FLTUD)
   res = res || is_unordered(src0, src1)
if (AND type)
    res = psrc & cmp_res
else
    res = psrc | cmp_res 
if (dest_vld) {
    Dest = res ? 0xffffffff_ffffffff : 0;
} else {
    pdst0 = res
    If (dual_destination) {
         if (AND type)
            pdst1 = psrc & !cmp_res
         else
            pdst1 = psrc | !cmp_res
     }
} 
If ( ( is_snan(src0) || is_snan(src1) || 
       (!fpcw.fcmp_quiet && (is_qnan(src0)|| is_qnan(src1))) ) &&
     (OR_type || psrc) ) {
    FPSW.invalid_op = 1
}
```

This is a floating point compare operation.  LT64 should be used for integer compares which differ in zero and NaN handling.

## FMACD– Double precision floating point multiply and add

**CASM assembler syntax:  **Three source, no flag operands

\[pred\] fmacd \<dst64\> = \<src0\_64\>, \<src1\_64\>, \<src2\_64\>

**Encoding:** 3src

**Immediate encoding:** Floating point

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

Src2 is always a GPR in the instruction encoding.   If the assembly code specifies src0 as a GPR and src2 as coming from a DSR, the assembler will automatically swap the src0 and src2 operands and set the ‘S’ bit in the instruction.

**Effect on flags: **

Floating point exception flags may be set by these instructions

**Description:**

```text
if (is_denormal(src0_64)) {
	src0_64 = 0; // Sign is retained
	fpsw.denormal_operand_flag = 1
}
if (is_denormal(src1_64)) {
	src1_64 = 0; // Sign is retained
	fpsw.denormal_operand_flag = 1
}
if (is_denormal(src2_64)) {
	src2_64 = 0; // Sign is retained
	fpsw.denormal_operand_flag = 1
}
dst64 = src0_64 + src1_64 * src2_64
if (is_denormal(dst_64)) {
	dst_64 = 0
	fpsw.underflow = 1
	fpsw.inexact = 1
}

```

All operands are floating point operands.  The multiply-add is performed as a fused operation as if the infinitely precise multiply result were added to the src0 operand and then rounded.

Any denormal operand is treated as if were zero and the denormal operand flag is set.  Any denormal result is flushed to zero and treated as an underflow.

See Section 31 for information about power and performance optimizations available to this instructions.

## FMACSH/FMACHHE/FMAC8H.(44/45/54/55)/FMAC48H.(4/5)– Floating point multiply accumulate

**CASM assembler syntax:  **Three source, no flag operands

\[pred\] fmacsh \<dst16\> = \<src0\_32\>, \<src1\_16\>, \<src2\_16\>

\[pred\] fmachhe \<dst19\> = \<src0\_16\>, \<src1\_16\>, \<src2\_16\>

\[pred\] fmac8h.44 \<dst\_fp16\_pair\> = \<src0\_fp16\_pair\>, \<src1\_fp8e4\_pair\>, \<src2\_fp8e4\>

\[pred\] fmac8h.45 \<dst\_fp16\_pair\> = \<src0\_fp16\_pair\>, \<src1\_fp8e4\_pair\>, \<src2\_fp8e5\>

\[pred\] fmac8h.54 \<dst\_fp16\_pair\> = \<src0\_fp16\_pair\>, \<src1\_fp8e5\_pair\>, \<src2\_fp8e4\>

\[pred\] fmac8h.55 \<dst\_fp16\_pair\> = \<src0\_fp16\_pair\>, \<src1\_fp8e5\_pair\>, \<src2\_fp8e5\>

\[pred\] fmac48h.4 \<dst\_fp16\_quad\> = \<src0\_fp16\_quad\>, \<src1\_4b\_quad\>, \<src2\_fp8e4\>

\[pred\] fmac48h.5 \<dst\_fp16\_quad\> = \<src0\_fp16\_quad\>, \<src1\_4b\_quad\>, \<src2\_fp8e\>

**Encoding:** 3src, no s2swap

**Immediate encoding:** Floating point except fmac48h without src0/src1 swap which uses a 4-bit unsigned integer.

In the case of fmac48h without src0/src1 swap, the 4-bit integer immediate is replicated for all four segments of src1\_4b\_quad.

Floating point except fmac48h\* without src0/src1 swap which will be integer format.

**SIMD exec****u****tion:** 

FMACSH and FMACHHE can operate SIMD-16 when requirements for SIMD-512b are met.

FMAC8H operates SIMD-16 (16 pairs, so effectively SIMD-32 when counting operations) when it meets the requirements for SIMD-512b operation.  It can operate SIMD-32 (32 pairs, so effectively SIMD-64 when counting operations) when requirements for SIMD-32 operation are met.

FMAC48H can operate up to SIMD-8 (8 quads, so effectively SIMD-32 when counting operations). It can operate SIMD-16 (16 quads, so effectively SIMD-64 when counting operations) when requirements for SIMD-32 operation are met (yes, the SIMD-32 terminology here is confusing).

**Encoding restrictions: **

Src2 is always a GPR. Unlike other FMAC instructions, there is no S0/S2 swap capability in these instructions.

**Effect on flags: **

Floating point exception flags may be set by these instructions

**Description:**

```text
fmacsh:  dst16 = src0_32 + src1_16 * src2_16
fmachhe: dst19 = src0_16 + src1_16 * src2_16
fmac8h.44: dst_fp16e6_pair = src0_fp16e6_pair + src1_fp8e4_pair * src2_fp8e4
fmac8h.45: dst_fp16e6_pair = src0_fp16e6_pair + src1_fp8e4_pair * src2_fp8e5
fmac8h.54: dst_fp16e6_pair = src0_fp16e6_pair + src1_fp8e5_pair * src2_fp8e4
fmac8h.55: dst_fp16e6_pair = src0_fp16e6_pair + src1_fp8e5_pair * src2_fp8e5
fmac48h.4: dst_fp16e6_quad = src0_fp16e6_quad + src1_fp4_quad->fp8_quad * src2_fp8e4
fmac48h.5: dst_fp16e6_quad = src0_fp16e6_quad + src1_fp4_quad->fp8_quad * src2_fp8e5


```

Except for src1 of fmac48h, all operands are floating point operands.  The multiply-add is performed as a fused operation as if the infinitely precise multiply result were added to the src0 operand and then rounded.

FMAC48H uses the 4-bit to 8-bit lookup table to translate src1 to FP8 format before doing the operation.  Which FP8 format is to be used after translation comes from Floating-point Control register 2.

FMAC8H.\* and FMAC48H.\* instructions always use 6-bit exponent format for FP16 operands.  The FP8 format is selected by the instruction opcode.  Flush-to-zero mode is not supported by these instructions.

FMACSH and FMACHHE use the floating-point control word to determine the format for 16-bit operands.

When operating SIMD-32, FMAC8H/FMAC48H packs 2 (16x2) or 4 (16x4/8x4) src2 values into the src2 GPR.  See section 15 for details.  Otherwise, the same src2 value is used for all vector elements.  For FMACSH and FMACHHE, this is the lower 16 bits of src2.  For FMAC8H, this is the lower 8 bits of src2.

See Section 31 for information about power and performance optimizations available to these instructions.

## FMACH /FMACE/FMACES/FMACS/FMACHS– Floating point multiply accumulate.

**CASM assembler syntax: **Three source, no flag operands

\[pred\] fmach \<dst16\> = \<src0\_16\>, \<src1\_16\>, \<src2\_16\>

\[pred\] fmace \<dst32\> = \<src0\_32\>, \<src1\_32\>, \<src2\_32\>

\[pred\] fmaces \<dst32\> = \<src0\_32\>, \<src1\_32\>, \<src2\_32\>

\[pred\] fmacs \<dst32\> = \<src0\_32\>, \<src1\>\_32, \<src2\_32\>

\[pred\] fmachs \<dst32\> = \<src0\_32\>, \<src1\_16\>, \<src2\_16\>

**Encoding:** 3src

**Immediate encoding:** Floating point

**SIMD exec****u****tion:** FMACS/FMACE/FMACES: SIMD-8

	When requirements for SIMD-256b are met, FMACH can operate SIMD-16 and FMACHS SIMD-8.  When requirements for SIMD-512b are met, FMACHS can operate SIMD-16.

	When requirements for SIMD-32 are met, FMACH and FMACHS can execute SIMD-32.

	See Section 2 for more information on SIMD-256b and SIMD-512b requirements.  See Section 15 for more information on SIMD-32 requirements.

**Encoding restrictions: **

Src2 is always a GPR in the instruction encoding.   If the assembly code specifies src0 as a GPR and src2 as coming from a DSR, the assembler will automatically swap the src0 and src2 operands and set the ‘S’ bit in the instruction.

On Schrodinger only, fmacs and fmace share an opcode.  The two instructions are differentiated by setting the lsb of the src2 identifier.  (1 == fmace; 0 == fmacs).  (Since operands are always 32-bits for these instructions, odd source register IDs cannot be specified.)

On Schrodinger only, fmaces and fmses (on a separate instruction page) also share opcodes and are differentiated by the src2 id lsb.  In this case, 0 == fmaces and 1 == fmses.

**Effect on flags: **

Floating point exception flags may be set by these instructions

**Description:**

```text
fmach: dst16 = src0_16 + src1_16 * src2_16
fmacs: dst32 = src0_32 + src1_32 * src2_32
fmace: dst19 = src0_32 + src1_19 * src2_19
fmaces: dst32 = src0_32 + src1_19 * src2_19
fmachs: dst32 = src0_32 + src1_16 * src2_16

```

All operands are floating point operands.  The multiply-add is performed as a fused operation as if the infinitely precise multiply result were added to the src0 operand and then rounded.

Note that the fmace instruction uses a full 32-bit source operand for the addend.  FP19 is a subset of FP32, so of course an operand that is FP19 format may also be used.

When executing SIMD-32, 2 (16x2 mode) or 4 (16x4 or 8x4 mode) values are packed into the 64-bit src2 GPR.  Otherwise, bits 15:0 of the src2 GPR are used for all operations.  See Section 15 for more information about src2 usage in the various SIMD-32 modes.

See Section 31 for information about power and performance optimizations available to these instructions.

## FMAXEH – Maximum exponent in FP16 vector

**CASM assembler syntax:  **1src0/1src1

	\[pred\] fmaxeh= \<src16\>

	\[pred\] fmaxeh \<dst16\> = \<src16\>

**Encoding:** 

**Immediate encoding:**  Floating point

**SIMD exec****u****tion:** SIMD-16

**Encoding restrictions: **

\<dst16\> is limited to memory-type DSR operands, register indirect, stack-push, and SP-indexed memory.  Fabric-index destination DSRs may not be used.  The memory address of the destination must be main memory.   No dcache, config space, GPR, etc. type destination is allowed.

**Effect on flags: **

Invalid operation exception can be set by this instruction if any source element is SNaN, or QNaN with the “qnan signals invalid operation” mode enabled.

**Description:**

The operand is scanned, searching for the maximum exponent value.  If any element is a NaN, the final result will be a NaN.  If any element is an infinity, the final result will be +infinity.  If all elements are 0, the final result will be +0.  Otherwise, the final result will be 1.0 \* 2^maxe.  In other words, the result sign will be zero, exponent equal to the maximum exponent in the vector, and the mantissa will be zero.

An internal accumulator is always used to hold intermediate results.  These accumulators are shared with dot-product instructions.  For more details on accumulators, see the FDPH instruction page.

FMAXEH destinations have the same semantics as dot-product destinations.  See the FDPH instruction page for restrictions and more information on how different destination types work.

## FMAXD– Double precision floating point maximum

**CASM assembler syntax:  **Two source, optional flag destination

	\[pred\] fmaxd.nf \<dst64\> = \<src0\_64\>, \<src1\_64\>

fmaxd \<dst64\> = \<src0\_64\>, \<src1\_64\>

**Encoding:** 2src

**Immediate encoding:**  Floating point

**SIMD exec****u****tion:** SIMD-2

**Encoding restrictions: **

None

**Effect on flags: **

Flag is set to 1 if src1 is selected; otherwise flag is set to 0.

**Description:**

```text
if (is_nan(src1))
	select = 0
else if (is_nan(src0))
	select = 1
else if (src0 < src1)
	select = 1
else
	select = 0
dest = select ? src1 : src0
dlag = select
// Note: See section Error! Reference source not found. for additional syntax options to control flag behavior. The default
// syntax uses “unconditional-true” for source flag, AND-mode, and p0 as dest flag.
if (flag_setting) {
	if (AND_type) {
	    pdst0 = psrc & flag
	} else {
	    pdst0 = psrc | flag
	}
	if (dual_destination) {
     if (AND type)
        pdst1 = psrc & !flag
     else
        pdst1 = psrc | !flag
   }
}
If ( ( is_snan(src0) || is_snan(src1) || 
       (!fpcw.fcmp_quiet && (is_qnan(src0)|| is_qnan(src1))) ) &&
     (!flag_setting || OR_type || psrc) ) {
    FPSW.invalid_op = 1
}

```

<br>

## FMIND – Double precision Floating point minimum

**CASM assembler syntax:  **Two source, optional flag destination

	\[pred\] fmind.nf \<dst64\> = \<src0\_64\>, \<src1\_64\>

fmind \<dst64\> = \<src0\_64\>, \<src1\_64\> 

**Encoding:** 2src

**Immediate encoding:**  Floating point

**SIMD exec****u****tion:** SIMD-2

**Encoding restrictions: **

None

**Effect on flags: **

Flag is set to 1 if src1 is selected; otherwise flag is set to 0.

**Description:**

```text
if (is_nan(src1))
	select = 0
else if (is_nan(src0))
	select = 1
else if (src0 >= src1)
	select = 1
else
	select = 0
dst = select ? src1 : src0
Flag = Select
// Note: See section Error! Reference source not found. for additional syntax options to control flag behavior. The default
// syntax uses “unconditional-true” for source flag, AND-mode, and p0 as dest flag.
if (flag_setting) {
	if (AND_type) {
	    pdst0 = psrc & flag
	} else {
	    pdst0 = psrc | flag
	}
	if (dual_destination) {
     if (AND type)
        pdst1 = psrc & !flag
     else
        pdst1 = psrc | !flag
   }
}
If ( ( is_snan(src0) || is_snan(src1) || 
       (!fpcw.fcmp_quiet && (is_qnan(src0)|| is_qnan(src1))) ) &&
     (!flag_setting || OR_type || psrc) ) {
    FPSW.invalid_op = 1
}
```

## FMOV64/FMOVD – move 64 bits of floating point data

**CASM assembler syntax:  **One source, optional flag operand

\[pred\] fmov64.nf \<dst64\> = \<src64\>

fmov64 \<dst64\> = \<src64\>

\[pred\] fmovd.nf \<dst64\> = \<src64\>

fmovd \<dst64\> = \<src64\>

**Encoding:**** **1src0/1src1

**Immediate encoding:** floating point

**SIMD exec****u****tion:** SIMD-4

**Encoding restrictions: **

None

**Effect on flags: **

Flag is set if operand is a floating point zero.

**Description:**

FMOVD is an alias for FMOV64; there are no functional differences.

```text
dst = src
flag = dst == +/-0.0
// Note: See section Error! Reference source not found. for additional syntax options to control flag behavior. The default
// syntax uses “unconditional-true” for source flag, AND-mode, and p0 as dest flag.
if (flag_setting) {
	if (AND_type) {
	    pdst0 = psrc & flag
	} else {
	    pdst0 = psrc | flag
	}
	if (dual_destination) {
     if (AND type)
        pdst1 = psrc & !flag
     else
        pdst1 = psrc | !flag
   }
}
```

Copies 64-bit data from source to destination.  If flag setting is enabled, flag is set when the source operand is floating point zero (i.e. +/- 0).

This instruction differs from the IMOV64 instruction in the immediate encoding and flag setting behavior. 

## FMSD– Double precision floating point multiply and subtract

**CASM assembler syntax:  **Three source, no flag operands

\[pred\] fmsd \<dst64\> = \<src0\_64\>, \<src1\_64\>, \<src2\_64\>

**Encoding:** 3src

**Immediate encoding:** Floating point

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

Src2 is always a GPR in the instruction encoding.   If the assembly code specifies src0 as a GPR and src2 as coming from a DSR, the assembler will automatically swap the src0 and src2 operands and set the ‘S’ bit in the instruction.

**Effect on flags: **

Floating point exception flags may be set by these instructions

**Description:**

```text
if (is_denormal(src0_64)) {
	src0_64 = 0; // Sign is retained
	fpsw.denormal_operand_flag = 1
}
if (is_denormal(src1_64)) {
	src1_64 = 0; // Sign is retained
	fpsw.denormal_operand_flag = 1
}
if (is_denormal(src2_64)) {
	src2_64 = 0; // Sign is retained
	fpsw.denormal_operand_flag = 1
}
dst64 = src0_64 - src1_64 * src2_64
if (is_denormal(dst_64)) {
	dst_64 = 0
	fpsw.underflow = 1
	fpsw.inexact = 1
}

```

All operands are floating point operands.  The multiply-subtract is performed as a fused operation as if the infinitely precise multiply result were added to the src0 operand and then rounded.

Any denormal operand is treated as if were zero and the denormal operand flag is set.  Any denormal result is flushed to zero and treated as an underflow.

See Section 31 for information about power and performance optimizations available to this instructions.

## FMSH/FMSS/FMSE/FMSES/FMSHS – Floating point multiply and subtract

**CASM bler syntax: **Three source, no flag operands

\[pred\] fmsh \<dst16\> = \<src0\_16\>, \<src1\_16\>, \<src2\_16\>

\[pred\] fmss \<dst32\> = \<src0\_32\>, \<src1\_32\>, \<src2\_32\>

\[pred\] fmse \<dst32\> = \<src0\_32\>, \<src1\_32\>, \<src2\_32\>

\[pred\] fmses \<dst32\> = \<src0\_32\>, \<src1\_32\>, \<src2\_32\>

\[pred\] fmshs \<dst32\> = \<src0\_32\>, \<src1\_16\>, \<src2\_16\>

**Encoding:** 3src

**Immediate encoding:** Floating point

**SIMD exec****u****tion:** Same as FMAC\* counterparts. See FMAC\* instruction page.

**Encoding restrictions: **

**	**Same as FMAC\* counterparts.  See FMAC\* instruction page.

**Effect on flags: **

Floating point exception flags may be set by these instructions

**Description:**

```text
fmsh: dst16 = src0_16 - src1_16 * src2_16
fmss: dst32 = src0_32 - src1_32 * src2_32
fmse: dst19 = src0_32 - src1_19 * src2_19
fmses: dst32 = src0_32 - src1_19 * src2_19
fmshs: dst32 = src0_32 - src1_16 * src2_16

```

These instructions are identical to their FMAC\* counterparts except that a subtract operation is performed instead of an add operation.  See the FMAC\* instruction page for further information.

## FMULD – Double precision floating-point multiply

**CASM assembler syntax: **Two source, no flag operands

\[pred\] fmuld \<dst64\> = \<src0\_64\>, \<src1\_64\>

**Encoding:** 2src

**Immediate encoding:** Floating point

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

None

**Effect on flags: **

FP exception flags can be set as a result of this operation.

**Description:**

```text
if (is_denormal(src0_64)) {
	src0_64 = 0; // Sign is retained
	fpsw.denormal_operand_flag = 1
}
if (is_denormal(src1_64)) {
	src1_64 = 0; // Sign is retained
	fpsw.denormal_operand_flag = 1
}
dst_64 = src0_64 * src1_64
if (is_denormal(dst_64)) {
	dst_64 = 0
	fpsw.underflow = 1
	fpsw.inexact = 1
}

```

Both sources and the destination are 64-bit floating-point values.  If Either source operand is denormal, it is converted to a same-signed zero before doing the multiplication.  The rounding mode is determined by the floating-point control word.  If the result of the operation after rounding is denormal, the result is flushed to zero and the operation is treated as if an underflow had occurred.  Other than the denormal handling, IEEE-754 compliant multiplication is performed.

## FMULHS/FMULSSH – Floating point mixed-precision multiply

**CASM assembler syntax:  **Two source, no flag operands

\[pred\] fmulhs \<dst32\> = \<src0\_32\>, \<src1\_16\>

\[pred\] fmulssh \<dst16\> = \<src0\_32\>, \<src1\_32\>

**Encoding:** 2src

**Immediate encoding:**  Floating point

**SIMD exec****u****tion:** SIMD-8

**Encoding restrictions: **

None

**Effect on flags: **

Floating point exception flags may be set by these instructions

**Description:**

```text
fmulhs: dst32 = src0_32 * src1_16
fmulssh: dst16 = src0_32 * src1_32
	
```

All operands are floating point operands and multiplication is done in conformance with IEEE-754.

## FNEGD – Double preciion Floating point negate (sign flip)

**CASM assembler syntax:  **One source, One destination, no flag operands

\[pred\] fnegd \<dst64\> = \<src64\>

**Encoding:** 1src0/1src1

**Immediate encoding:**  Floating point

**SIMD exec****u****tion:** SIMD-2

**Encoding restrictions: **

None

**Effect on flags: **

None

**Description:**

```text
dst = {~src[63], src[62:0]}
```

<br>

## FNORMD – Set exponent of double precision floating point number to 0

**CASM assembler syntax:  **One source, One destination, no flag operands

\[pred\] fnormd \<dst64\> = \<src64\>

**Encoding:** 1src0/1src1

**Immediate encoding:**  floating point

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

None

**Effect on flags: **

The floating-point invalid operation exception flag may be set.

**Description:**

If the operand is denormal, it is converted to a same-signed zero and the denormal operand flag is set.

If the operand is an SNaN, convert to QNaN and signal invalid operation.

If the operand is QNaN, zero, or infinity, the source operand is returned as the result.

The exponent is set to the bias used by the format of the source operand, and the mantissa is set to the mantissa of the source operand.

## FRINTH/FRINTS/FRINTD – Half/Single/Double precision round to integer

**CASM assembler syntax:**  One source, One destination, no flag operands

	\[pred\] frinth\[rnd\_mode\] \<dst16\> = \<src16\>

\[pred\] frints\[rnd\_mode\] \<dst32\> = \<src32\>

\[pred\] frintd\[rnd\_mode\] \<dst64\> = \<src64\>

**Encoding:** 1src0/1src1

**Immediate encoding:** Floating point

**SIMD exec****u****tion:** FRINTH: SIMD-16; FRINTS: SIMD-8; FRINTD: SIMD-1

**Encoding restrictions: **

If used with a src0 operand, and bit 9 is set, bits 8:6 of the instruction are used as the rounding mode; otherwise, the rounding mode from the FP control word is used.

If used with a src1 operand, and the operand is not an immediate, and bit 15 of the instruction is set, bits 14:12 of the instruction are used as the rounding mode; otherwise the rounding mode from the FP control word is used.  Note that it is not possible to specify the rounding mode with an immediate src1 operand.

SP-indexed src1 or destination operands are not allowed; the rounding mode encoding overlaps with the index encoding.

**Effect on flags: **

Floating point invalid operation flag can be set on a SnaN operand or QnaN operand when invalid-operation on QnaN is enabled in the floating-point control word.

Floating point inexact will be set on inexact result only when the rounding mode comes from the floating point control word.  Floating point inexact is not set when rounding according to the rounding mode specified by the instruction.

Floating point overflow can be set when using the FRINTH instruction with certain programmable bias settings.  In this case, the inexact flag will be set even when the rounding mode is provided by the instruction.

The denormal operand flag will be set by the FRINTD instruction in case of a denormal source value.

**Description:**

The source operand is rounded to an integer, remaining in the same floating point format as the source.

Note that if using fp16e5 format with programmable bias greater than 20 or fp16e6 format with programmable bias greater than 53 it is possible for the rounding operation to overflow.  In case of overflow, rounding can result in either infinity or max-representable, depending on rounding mode.  Max-value will **not** be an integer in this case.  Note that if rounding towards zero, it is not possible for overflow to happen.

```text
if (FRINTD && is_denormal(src1_64)) {
	src1_64 = 0; // Sign is retained
	fpsw.denormal_operand_flag = 1
}
if (is_nan(src1)) {
	if ((is_snan(src1)) || fpcw.invld_oprnd_on_qnan)
           fpsw.invalid_op = 1
	dst = DEFAULT_QNAN
} else {
dst = round_to_integer(src1)
}
```

## FS2D – Single precision to double precision floating-point convert

**CASM assembler syntax:****  **One source, One destination, no flag operands

\[pred\] fs2d \<dst64\> = \<src1\_32\>

**Encoding:** 1src0/1src1

**Immediate encoding:** Floating point

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

None

**Effect on flags: **

Floating point exception flags may be set.

**Description:**

The FP32 source operand is converted to FP64 and stored in the destination operand.  Denormal source operands are handled according to IEEE rules; they are **not** flushed to zero.

```text
Dest = convert-to-double(src1_32)
```

## FSCALEH – Scale exponent of half-precision operand

**CASM assembler syntax:  **Two source, no flag operands

\[pred\] fscaleh \<dst16\> = \<src0\_16\>, \<src1\_16\>

**Encoding:** 2src

**Immediate encoding:**  If src0 and src1 are swapped, floating point; otherwise, integer.

**SIMD exec****u****tion:** SIMD-8

**Encoding restrictions: **

None

**Effect on flags: **

Floating point exception flags may be set as a result of this instruction

**Description:**

This instruction adds a signed integer value (from src1) to the exponent of the src0 operand, rounds, and returns the result.  The source and destination FP16 format comes from the floating-point-scale configuration register.  This allows this instruction to be used to perform format conversions between different FP16 formats.

All three operands are 16 bits.  Source 1 is a 16-bit signed integer operand.   On Schrodinger, Only the lower 10 bits of src1 are used (bit 9 is the sign bit); the upper 6 bits are ignored; on Heisenberg, all 16 bits are used.

Note that if doing a format conversion from one exponent size to another, the bias adjustment must be included in the scale value; it is not done automatically.

<br>

## FSCALES – scale exponent of single-precision operand

**CASM assembler syntax:  **Two source, no flag operands

\[pred\] fscales \<dst32\> = \<src0\_32\>, \<src1\_16\>

**Encoding:** 2src

**Immediate encoding:**  If src0 and src1 are swapped, floating point; otherwise, integer.

**SIMD exec****u****tion:** SIMD-4

**Encoding restrictions: **

None

**Effect on flags: **

Floating point exception flags may be set as a result of this instruction

**Description:**

This instruction adds a signed integer value (from src1) to the exponent of the src0 operand, rounds, and returns the result.

Destination and source 0 are 32-bit operands.  Source 1 is a 16-bit signed integer operand.   On Schrodinger, only the lower 10 bits of src1 are used (bit 9 is the sign bit); the upper 6 bits are ignored.  On Heisenberg, all 16 bits are used.

## FSCALED – scale exponent of double-precision operand

**CASM assembler syntax:  **Two source, no flag operands

\[pred\] fscaled \<dst64\> = \<src0\_64\>, \<src1\_16\>

**Encoding:** 2src

**Immediate encoding:**  If src0 and src1 are swapped, floating point; otherwise, integer.

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

None

**Effect on flags: **

Floating point exception flags may be set as a result of this instruction

**Description:**

```text
if (is_denormal(src0_64)) {
	src0_64 = 0; // Sign is retained
	fpsw.denormal_operand_flag = 1
}
if (is_snan(src0_64) || (is_qnan(src0_64) and fpcw.qnan_signals_invld_op))
	Fpsw.invalid_op = 1
}
if (is_nan(src0_64))
   dst64 = default_qnan
else if (is_zero(src0_64) or is_inf(src0_64)) {
   dst64 = src0_64
else {
   dst_64 = src0_64
   dst.exp += src1
   dst = round(dst)
   if (is_denormal(dst)) {
      flush_to_zero(dst)
      fpsw.underflow = 1
      fpsw.inexact = 1
   }
}
```

If the src0 operand is denormal, it is first converted to a same-signed zero and the denormal operand exception flag is set.

If the src0 operand is NaN, QNaN is returned.

If the src0 operand is infinity or zero, the src0 operand is returned unchanged.

Otherwise, the signed integer value from src1 is added to the exponent of the src0 operand, and rounded, possibly underflowing or underflowing.  The rounded result is returned.

Destination and source 0 are 64-bit floating point values.  Source 1 is a 16-bit signed integer operand.

## FSQRD – Double precision floating-point square

**CASM assembler syntax:  **One source, One destination, no flag operands

\[pred\] fsqrd \<dst64\> = \<src64\>

**Encoding:** 1src0/s1src1

**Immediate encoding:**  Floating point

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

None

**Effect on flags: **

FP exception flags can be set as a result of this operation.

**Description:**

```text
if (is_denormal(src64)) {
	src64 = 0; // Sign is retained
	fpsw.denormal_operand_flag = 1
}
dst_64 = src64 * src64
if (is_denormal(dst_64)) {
	dst_64 = 0
	fpsw.underflow = 1
	fpsw.inexact = 1
}

```

The source and the destination are 64-bit floating-point values.  If the source operand is denormal, it is converted to a same-signed zero before doing the multiplication.  The rounding mode is determined by the floating-point control word.  If the result of the operation after rounding is denormal, the result is flushed to zero and the operation is treated as if an underflow had occurred.  Other than the denormal handling, IEEE-754 compliant multiplication is performed.

## FSSQRH/FSSQRS/FSSQR8\_4/FSSQR8\_5 – Floating point sum of squares

**CASM assembler syntax:  **One source, One destination, no flag operands

\[pred\] fssqrh \<dst16\> = \<src16\>

\[pred\] fssqrhs \<dst32\> = \<src16\>

	\[pred\] fssqrs \<dst32\> = \<src32\>

\[pred\] fssqrsh \<dst16\> = \<src32\> 

\[pred\] fssqr8h.4 \<dst16\> = \<src\_fp8e4\_pair\>

\[pred\] fssqr8h.5 \<dst16\> = \<src\_fp8e5\_pair\>

\[pred\] fssqr8s.4 \<dst32\> = \<src\_fp8e4\_pair\>

\[pred\] fssqr8s.5 \<dst32\> = \<src\_fp8e5\_pair\>

**Encoding:** 1src0/1src1

**Immediate encoding:** Floating point

Instructions with an fp8 pair source operand will have the immediate replicated on both elements of the pair.

**SIMD exec****u****tion:** 

FSSQRH/FSSQRHS: SIMD-16; FSSQRS/FSSQRSH: SIMD-; FSSQR8H/FSSQR8S: SIMD-16.  Note that FSSQR8H/FSSQR8S is SIMD-16 from the perspective that 16 pairs operations are performed, for a total of 32 operations.

**Encoding restrictions: **

\<dst16\>/\<dst32\> are limited to memory-type DSR operands, register indirect, stack-push, and SP-indexed memory.  The memory address of the destination must be main memory.   No dcache, config space, GPR, etc. type destination is allowed.

**Effect on flags: **

Floating point exception flags may be set.

**Description:**

These instructions are identical to the dot product instructions except that both source operands are the same.   instructions should be used instead of the dot product instructions for sum-of-squares operations in order to avoid performance loss due to memory conflicts when it is attempted to read the same data twice.

See the FDP\* instruction page for more details.

<br>

## FSUBD – Double precision floating-point subtract

**CASM assembler syntax: **Two source, no flag operands

\[pred\] fsubd \<dst64\> = \<src0\_64\>, \<src1\_64\>

**Encoding:** 2src

**Immediate encoding:** Floating point

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

None

**Effect on flags: **

FP exception flags can be set as a result of this operation.

**Description:**

```text
if (is_denormal(src0_64)) {
	src0_64 = 0; // Sign is retained
	fpsw.denormal_operand_flag = 1
}
if (is_denormal(src1_64)) {
	src1_64 = 0; // Sign is retained
	fpsw.denormal_operand_flag = 1
}
dst_64 = src0_64 - src1_64
if (is_denormal(dst_64)) {
	dst_64 = 0
	fpsw.underflow = 1
	fpsw.inexact = 1
}

```

Both sources and the destination are 64-bit floating-point values.  If Either source operand is denormal, it is converted to a same-signed zero before doing the subtraction.  The rounding mode is determined by the floating-point control word.  If the result of the operation after rounding is denormal, the result is flushed to zero and the operation is treated as if an underflow had occurred.  Other than the denormal handling, IEEE-754 compliant subtraction is performed.

## FSUBHS/FSUBSH/FSUBRHS/FSUBRSH – Floating point mixed-precision subtract

**CASM assembler syntax: **Two source, no flag operands

\[pred\] fsubhs \<dst32\> = \<src0\_32\>, \<src1\_16\>

\[pred\] fsubsh \<dst16\> = \<src0\_32\>, \<src1\_16\>

\[pred\] fsubrhs \<dst32\> = \<src0\_32\>, \<src1\_16\>

\[pred\] fsubrsh \<dst16\> = \<src0\_32\>, \<src1\_16\>

**Encoding:** 2src

**Immediate encoding:** Floating point

**SIMD exec****u****tion:** SIMD-16

**Encoding restrictions: **

None

**Effect on flags: **

FP exception flags can be set as a result of this operation.

**Description:**

```text
fsubhs: dst_32 = src0_32 - src1_16
fsubsh: dst_16 = src0_32 – src1_16
fsubrhs: dst_32 = - src0_32 + src1_16
fsubrsh: dst_16 = - src0_32 + src1_16

```

All three operands are floating point operands.  The rounding mode and format of FP16 operands is determined by the floating-point control word.  IEEE-754 compliant subtraction is performed.

## FUND– Floating point test for unordered values

**CASM assembler syntax:  **

fund \<src0\_64\>, \<src1\_64\>

fund \<dst\_64\> = \<src0\_64\>, \<src1\_64\>

fund\[.and|.or\] \<pdst\> = \<src0\_64\>, \<src1\_64\>, \<psrc\>

**Encoding:** 2src

**Immediate encoding:** floating point

**SIMD exec****u****tion:** SIMD-2

**Encoding restrictions: **

None

**Effect on flags: **

	Flags set to result of compare

Floating point invalid operation flag may be set.

**Description:**

```text
res = is_nan(src0) || is_nan(src1)
if (AND type)
    res = psrc & cmp_res
else
    res = psrc | cmp_res 
if (dest_vld) {
    Dest = res ? 0xffffffff_ffffffff : 0;
} else {
    pdst0 = res
    If (dual_destination) {
         if (AND type)
            pdst1 = psrc & !cmp_res
         else
            pdst1 = psrc | ~cmp_res
     }
}
If ( ( is_snan(src0) || is_snan(src1) || 
       (!fpcw.fcmp_quiet && (is_qnan(src0)|| is_qnan(src1))) ) &&
     (OR_type || psrc) ) {
    FPSW.invalid_op = 1
}

```

Scalar operations set C-flags. Vector operations set V-flags.

## FUNH/FUNS – Floating point test for unordered values

**CASM assembler syntax:  **

funh \<src0\_16\>, \<src1\_16\>

funh \<dst16\> = \<src0\_16\>, \<src1\_16\>

funh\[.and|.or\] \<pdst\> = \<src0\_16\>, \<src1\_16\>, \<psrc\> 

funs \<src0\_32\>, \<src1\_32\>

funs \<dst32\> = \<src0\_32\>, \<src1\_32\>

funs\[.and|.or\] \<pdst\> = \<src0\_32\>, \<src1\_32\>, \<psrc\>

**Encoding:** 2src

**Immediate encoding:** floating point

**SIMD exec****u****tion:** SIMD-8 (FUNH); SIMD-4 (FUNS)

**Encoding restrictions: **

None

**Effect on flags: **

	Flags set to result of compare

Floating point invalid operation flag may be set.

**Description:**

```text
res = is_nan(src0) || is_nan(src1)
if (AND type)
    res = psrc & cmp_res
else
    res = psrc | cmp_res 
if ((arch == Schrodinger) && dest_vld && dest_is_fabric){
	 // for Schrodinger hardware indexed transmit state machine.  See Section Error! Reference source not found. and Error! Reference source not found..
    dest = src0;
    fab_ctrl = flag;  // For 32-bit, both halfwords are marked ctrl.
} else if (dest_vld) {
    if (funh)
		Dest = res ? 0xffff : 0;
	  Else
		Dest = res ? 0xffffffff : 0
} else {
    pdst0 = res
    If (dual_destination) {
         if (AND type)
            pdst1 = psrc & !cmp_res
         else
            pdst1 = psrc | ~cmp_res
     }
}
If ( ( is_snan(src0) || is_snan(src1) || 
       (!fpcw.fcmp_quiet && (is_qnan(src0)|| is_qnan(src1))) ) &&
     (OR_type || psrc) ) {
    FPSW.invalid_op = 1
}

```

Scalar operations set C-flags. Vector operations set V-flags.

## IDIVU16 – Unsigned integer divide and modulo

**CASM assembler syntax:  **Two source

\[pred\] idivu16 \<dst32\> = \<src0\_16\>, \<src1\_16\> 

\[pred\] idivu16 \<src0\_32\> = \<src0\_16\>, imm12

**Encoding:**** **2src, 2src-imm12

**Immediate encoding:** integer

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

**Effect on flags: **

None

**Description:**

Unsigned division of src0/src1 is performed.  The quotient is written to dst32\[15:0\].  The remainder is written to dst32\[31:16\].

If src1 is zero, an integer-divide-by-zero fault is raised.  This is generally unrecoverable except by software running externally using the configuration interface.

It takes 16 or 17 cycles (data dependent) to execute an integer divide instruction.  During this time, the pipeline is stalled, and no other thread will interrupt until the divide is completed.

## IMOV64 – move 64 bits of integer data

**CASM assembler syntax:  **One source, optional flag operand

\[pred\] imov64.nf \<dst64\> = \<src64\>

imov64 \<dst64\> = \<src64\>

**Encoding:**** **1src0, 1src1

**Immediate encoding:** integer

**SIMD exec****u****tion:** SIMD-4

**Encoding restrictions: **

None

**Effect on flags: **

Flag is set if operand is an integer zero.

**Description:**

```text
dst = src
flag = dst == 0
// Note: See section Error! Reference source not found. for additional syntax options to control flag behavior. The default
// syntax uses “unconditional-true” for source flag, AND-mode, and p0 as dest flag.
if (flag_setting) {
	if (AND_type) {
	    pdst0 = psrc & flag
	} else {
	    pdst0 = psrc | flag
	}
	if (dual_destination) {
     if (AND type)
        pdst1 = psrc & !flag
     else
        pdst1 = psrc | !flag
   }
}
```

Copies 64-bit data from source to destination.  If flag setting is enabled, flag is set when the source operand is an integer zero.

This instruction differs from the FMOV64 instruction in the immediate encoding and flag setting behavior. 

```text

```

```text

```

## IMUL32 – 32-bit Integer multiply with 32-bit result

**CASM assembler syntax:  **Two source, no flag operands

\[pred\] imul32 \<dst32\> = \<src0\_32\>, \<src1\_32\>

**Encoding:** 2src, 2src-imm12

**Immediate encoding:**  Integer

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

None

**Effect on flags: **

None

**Description:**

```text
Dst[31:0] = src0[31:0] * src1[31:0]
```

This instruction performs a 32-bit x 32-bit integer multiply, producing a 32-bit result.

## IMUL32UD – Unsigned double-width 32-bit Integer multiply

**CASM assembler syntax:  **Two source, no flag operands

\[pred\] imul32ud \<dst64\> = \<src0\_32\>, \<src1\_32\>

**Encoding:** 2src, 2src-imm12

**Immediate encoding:**  Integer

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

**Effect on flags: **

None

**Description:**

```text
Dst[63:0] = src0[31:0] * src1[31:0] // Multiply is ***unsigned***
```

This instruction performs a 32-bit x 32-bit unsigned integer multiply, producing a full 64-bit result. 

## JC/JNC – Conditional jump

**CASM assembler syntax:  **

jc\[.pt|.pnt\]\[.term\] \<src1\_16\>

jnc\[.pt|.pnt\]\[.term\] \<src1\_16\>

**Encoding:** 1srcdr

jc is a pseudo-op for “p0? jmp \<src16\>” which may be either JMP or JMPT depending on whether “.term” is present.

jnc is a pseudo-op for “!p0? jmp \<src16\>” which may be either JMP or JMPT depending on whether “.term” is present

**Immediate encoding:**  imm14

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

**	**See restrictions for JMP instruction.

**Effect on flags: **

None

**Description:**

The JC instruction will jump to the target address specified by \<src\> if C-flag 0 is set; the JNC instruction will jump to the target address if C-flag 0 is clear.  If the target address is an immediate, the immediate14 value should be target\_address\[14:1\].  The least significant bit of the address is implicitly 0.  For indirect jumps, the target address should be the full 15-bit 32-bit aligned address; the lsb will be ignored.

A .term completer is allowed on these instructions.  If specified, the instruction will jump if the condition is True.  If the condition is false, the task is terminated.

A Static prediction hint can be given using the .pt (predicted taken) or .pnt (predicted not taken) completers.  If not specified, .pnt is the default.  There is no functional difference between predicted taken and not taken branches, but performance will be improved when a branch is correctly predicted.

## JMP – conditional or unconditional jump.

**CASM assembler syntax:  **

\[pred\] jmp\[.pt|.pnt\] \<src1\_16\>

Jc\[.pt|.pnt\] \<src1\_16\>

Jnc\[.pt|.pnt\] \<src1\_16\>

**Encoding:** 1srcdr

**Immediate encoding:**  imm14

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

The assembler differentiates a jmp from a jmpt by the presence of a “.term” completer.  See the JMPT instruction page for predicated jumps with termination.  

A JMP opcode with the 3-bit predicate field encoded as 111—terminate – is not allowed.

Source operand may not be a DSR in microthread mode or a non-single-step DSR with vector length not equal to one.

jc is an alias for p0? jmp

jnc is an alias for !p0? jmp

Static prediction (.pt/.pnt) is encoded using bit 0 of the destination field.  Set to 1 for predicted taken, 0 for predicted not taken.  The default when \[.pt|.pnt\] is not specified is predicted not taken.

The remaining bits of the destination operand field are ignored.

The hardware ignores the static prediction for unconditional jumps, but it is preferable that the JMP\_PT opcode is used for unconditional jumps.

**Effect on flags: **

None

**Description:**

The JMP instruction jumps to the target address.  If a predicate operand is supplied the branch is conditional based on the resolved predicate.

 If the target address is an immediate, the immediate14 value should be target\_address\[14:1\].  The least significant bit of the address is implicitly zero. The assembly language operand should be a 15-bit value or label; the assembler will encode the instruction correctly.  For indirect jumps, the target address should be the full 15-bit 32-bit aligned address; the lsb will be ignored.

A Static prediction hint can be given using the .pt (predicted taken) or .pnt (predicted not taken) completers.  If not specified, .pnt is the default.  There is no functional difference between predicted taken and not taken branches, but performance will be improved when a branch is correctly predicted.

<br>

## JMPT – Conditionally jump or terminate

**CASM assembler syntax:  **

\<pred\> jmp\[.pt|.pnt\].term \<src1\_16\>

Jc\[.pt|.pnt\].term \<src1\_16\>

Jnc\[.pt|.pnt\].term \<src1\_16\>

**Encoding:** 1srcdr

**Immediate encoding:**  imm14

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

The assembler differentiates jmp and jmpt opcodes by the presence of the “.term” completer.  Unlike every other instruction, the behavior implied by “.term” is implicit in the opcode and is NOT encoded in the 3-bit predicate field.

The predicate field of this instruction may **not** be unconditionally true (011).  See the JMP instruction page for unconditional jumps.  It also may not be 111 – terminate.

Source operand may not be a DSR in microthread mode or a non-single-step DSR with vector length not equal to one.

jc.term is an alias for p0? jmp.term

jnc.term is an alias for !p0? jmp.term

Static prediction (.pt/.pnt) is encoded using bit 0 of the destination field.  Set to 1 for predicted taken, 0 for predicted not taken.  The default when \[.pt|.pnt\] is not specified is predicted not taken.

The remaining bits of the destination operand field are ignored.

**Effect on flags: **

None

**Description:**

The JMPT instruction jumps to the target address if the resolved predicate is true, or it terminates the main thread if the resolved predicate is false.

 If the target address is an immediate, the immediate14 value should be target\_address\[14:1\].  The least significant bit of the address is implicitly zero. The assembly language operand should be a 15-bit value or label; the assembler will encode the instruction correctly.  For indirect jumps, the target address should be the full 15-bit 32-bit aligned address; the lsb will be ignored.

A Static prediction hint can be given using the .pt (predicted taken) or .pnt (predicted not taken) completers.  If not specified, .pnt is the default.  There is no functional difference between predicted taken and not taken branches, but performance will be improved when a branch is correctly predicted.

## LD16 – Load 16-bit value to GPR

**CASM assembler syntax:  **One source, One destination, no flag operands

\[pred\] ld16 \<gpr\_dst\> = \<src1\_16\>

\[pred\] mov16 \<gpr\_dst\> = \<src1\_16\> // may be deprecated for load ops

ld16\<.z|.n\> \<gpr\_dst\> = \<src1\_16\>\[, \<flag\_src\>\] 

mov16\<.z|.n\> \<gpr\_dst\> = \<src1\_16\>\[, \<flag\_src\>\] // may be deprecated for load ops

**Encoding:**** **1srcdr

**Immediate encoding:**  imm15 (address)

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

None

**Effect on flags: **

.Z variant sets flag destination to 1 when the source operand is zero; otherwise, set to zero.  The .N variant sets the flag destination to the value of src1\[15\].

**Architecture specific**** behavior changes:**

hen used with an immediate address, addresses 0x00 and above map into the configuration and dcache space.  he actual address will 0x8000 + encoded address.

**Description:**

While the LD16 instruction can be used with any src1 operand type, it is primarily intended to load a GPR from an address specified by a 15-bit immediate operand.

When used with a 15-bit immediate operand, the operand is a memory address. 

When \[s1dsr\] is used as the source operand, the DSR may not be microthreaded.  It must either have length=1 or be single-step.  Length=0 operations will be a NOP just as any other length=0 vector op.  If the DSR references memory, it uses a 16-bit operand size.  The DSR may be a fabric vector, though that is not anticipated to be particularly useful.

The flag-setting variants write cflag0/vflag0.  They may be given a flag\_src which is ANDed into the destination flag.  If no flag\_src is provided, “unconditionally true” is used instead.  Note that while it is expected that this instruction would not normally be used with a src1 DSR which has the “VF” bit set, there is nothing forbidding it.

## LD16RP

**CASM assembler syntax:  **One source, One destination, no flag operands

\[pred\] ld16rp \<gpr\_dst\> = \<src1\_32\>

**Encoding:** 1srcdr

**Immediate encoding:**  imm14 (address)

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

Destination must be R0, R2, R4, R6, R8, R10, R12, or R14.

**Effect on flags: **

None

**Architecture specific behavior changes:**

On Schrodenberg, when using an immediate address, the entire address space cannot be accessed; only the lower 64KB.

**Description:**

A 32-bit source operand is written to a pair GPRs which must begin with either R0, R2, R4, R6, R8, R10, R12, or R14.  The first GPR gets 15:0 of the 32-bit word, the second gets bits \[31:16\].  Both destinations are zero-extended.

When used with a 14-bit immediate operand, the operand is a memory address, NOT data. It is scaled by a factor of two.  In other words, the lsb is implicitly 0 and 15 bits of address space are addressable.  

When \[s1dsr\] is used as the source operand, the DSR may not be microthreaded.  It must either have length=1 or be single-step.  Length=0 operations will be a NOP just as any other length=0 vector op.

## LD16RQ

**CASM assembler syntax:  **One source, One destination, no flag operands

\[pred\] ld16rq \<gpr\_dst\> = \<src1\_64\>

**NOTE: This was previously called ld64.**

**Encoding:** 1srcdr

**Immediate encoding:**  imm14 (address)

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

Destination must be R0, R4, R8, or R12

**Effect on flags: **

None

**Architecture specific behavior changes:**

On Schrodenberg, when using an immediate address, the entire address space cannot be accessed; only the lower 64KB.

**Description:**

A 64-bit word is read and is written to a set of 4 GPRs which must begin with either R0, R4, R8, or R12.  The first GPR gets 15:0 of the 64 bit word, the second gets bits \[31:16\] and so on.

When used with a 14-bit immediate operand, the operand is a memory address, NOT data. It is scaled by a factor of two.  In other words, the lsb is implicitly 0 and all 15 bits of address space are addressable.  

When used with a register-indirect address, the address must be 64-bit aligned.

When used with an immediate address or any memory addressing other than register-indirect, the address must be 32-bit aligned. 

When \[s1dsr\] is used as the source operand, the DSR may not be microthreaded.  It must either have length=1 or be single-step.  Length=0 operations will be a NOP just as any other length=0 vector op.  If the DSR references memory, it uses a 64-bit operand size.

On Schrodinger, If the source operand is a GPR, it is treated as a 16-bit source and all four destination registers are written with the same value.  The src1 GPR may be any of the 16 GPRs in this case.

On Heisenberg, If the source operand is a GPR, it is treated the same as any other src1 operand, and all 64 bits of the register are used.  It is required that the register source is a 64-bit GPR in this case.

## LD16XTD – Load 16-bit value to GPR and sign extend to 64 bits

**CASM assembler syntax: **One source, One destination, no flag operands

\[pred\] ld16xtd \<gpr\_dst\> = \<src1\_16\>

\[pred\] sxtd1664 \<gpr\_dst\> = \<src1\_16\>

**Encoding:**** **1srcdr

**Immediate encoding:** imm15 (address)

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

None

**Effect on flags: **

None

**Architecture specific behavior changes:**

On Schrodenberg, when using an immediate address, the entire address space cannot be accessed; only the lower 64KB.

**Description:**

While the LD16XTD instruction can be used with any src1 operand type, it is primarily intended to load a GPR from an address specified by a 15-bit immediate operand.

When used with a 15-bit immediate operand, the operand is a memory address. 

When \[s1dsr\] is used as the source operand, the DSR may not be microthreaded.  It must either have length=1 or be single-step.  Length=0 operations will be a NOP just as any other length=0 vector op.  If the DSR references memory, it uses a 16-bit operand size.  The DSR may be a fabric vector, though that is not anticipated to be particularly useful.

## LD32 – Load 32-bit value to GPR

**CASM assembler syntax:  **One source, One destination, no flag operands

\[pred\] ld32 \<gpr\_dst\> = \<src1\_32\> 

\[pred\] mov32 \<gpr\_dst\> = \<src1\_32\>

ld32\<.z|.n\> \<gpr\_dst\> = \<src1\_32\> 

mov32\<.z|.n\> \<gpr\_dst\> = \<src1\_32\>

**Encoding:**** **1srcdr

**Immediate encoding:**  imm14 (address)

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

None

**Effect on flags: **

.Z variant sets flag destination to 1 when the source operand is zero; otherwise, set to zero.  The .N variant sets the flag destination to the value of src1\[31\].

**Architecture specific behavior changes:**

On Schrodenberg, when using an immediate address, the entire address space cannot be accessed; only the lower 64KB.

**Description:**

On Schrodinger, LD32 and LD16RP alias to the same instruction.  On Heisenberg, which has true 64-bit GPRs, the two instructions are different opcodes and will do different things.  When writing code intended to be portable, the opcode should be chosen carefully.  MOV32 on Heisenberg will map to LD32.

While the LD32 instruction can be used with any src1 operand type, it is primarily intended to load a GPR from an address specified by a 14-bit immediate operand.  

When used with a 14-bit immediate operand, the operand is a memory address, NOT data. It is scaled by a factor of two.  In other words, the lsb is implicitly 0 and all 15 bits of address space are addressable.  

When \[s1dsr\] is used as the source operand, the DSR may not be microthreaded.  It must either have length=1 or be single-step.  Length=0 operations will be a NOP just as any other length=0 vector op.

The flag-setting variants write cflag0/vflag0.  They may be given a flag\_src which is ANDed into the destination flag.  If no flag\_src is provided, “unconditionally true” is used instead.  Note that while it is expected that this instruction would not normally be used with a src1 DSR which has the “VF” bit set, there is nothing forbidding it.

## LD32XTD – Load 32-bit value to GPR and sign extend to 64 bits

**CASM assembler syntax: **One source, One destination, no flag operands

\[pred\] ld32xtd \<gpr\_dst\> = \<src1\_32\> 

\[pred\] sxtd32 \<gpr\_dst\> = \<src1\_32\>

**Encoding:**** **1srcdr

**Immediate encoding:** imm14 (address)

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

None

**Effect on flags: **

None

**Architecture specific behavior changes:**

On Schrodenberg, when using an immediate address, the entire address space cannot be accessed; only the lower 64KB.

**Description:**

While the LD32XTD instruction can be used with any src1 operand type, it is primarily intended to load a GPR pair from an address specified by a 14-bit immediate operand.  

When used with a 14-bit immediate operand, the operand is a memory address, NOT data. It is scaled by a factor of two.  In other words, the lsb is implicitly 0 and all 15 bits of address space are addressable.  

When \[s1dsr\] is used as the source operand, the DSR may not be microthreaded.  It must either have length=1 or be single-step.  Length=0 operations will be a NOP just as any other length=0 vector op.

## LD64 – Load 64 bits of data to a GPR

**CASM assembler syntax:  **One source, One destination, no flag operands

\[pred\] ld64 \<gpr\_dst\> = \<src1\_64\> 

\[pred\] mov64 \<gpr\_dst\> = \<src1\_64\>

ld64\<.z|.n\> \<gpr\_dst\> = \<src1\_64\> 

mov64\<.z|.n\> \<gpr\_dst\> = \<src1\_64\>

**Encoding:** 1srcdr

**Immediate encoding:**  imm14 (address)

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

None

**Effect on flags: **

.Z variant sets flag destination to 1 when the source operand is zero; otherwise, set to zero.  The .N variant sets the flag destination to the value of src1\[63\].

**Architecture specific behavior changes:**

On Schrodenberg, when using an immediate address, the entire address space cannot be accessed; only the lower 64KB.

**Description:**

A 64-bit word is read from memory or from the fabric and is written to a 64-bit GPR.

When used with a 14-bit immediate operand, the operand is a memory address, NOT data. It is scaled by a factor of two.  In other words, the lsb is implicitly 0 and all 15 bits of address space are addressable.  

When used with a register-indirect address, the address must be 64-bit aligned.

When used with an immediate address or any memory addressing other than register-indirect, the address must be 32-bit aligned. 

When \[s1dsr\] is used as the source operand, the DSR may not be microthreaded.  It must either have length=1 or be single-step.  Length=0 operations will be a NOP just as any other length=0 vector op.  If the DSR references memory, it uses a 64-bit operand size.

The flag-setting variants write cflag0/vflag0.  They may be given a flag\_src which is ANDed into the destination flag.  If no flag\_src is provided, “unconditionally true” is used instead.  Note that while it is expected that this instruction would not normally be used with a src1 DSR which has the “VF” bit set, there is nothing forbidding it.

|  |  |
| --- | --- |
|  |  |
|  |  |
|  |  |
|  |  |
|  |  |
|  |  |
|  |  |

## LDCFG128 – Load 128-bit configuration register

**CASM assembler syntax: **One source, One destination, no flag operands

\[pred\] \<cfg128dst\> = \<src1\_128\>

**Encoding:** 1srcdr

**Immediate encoding:**  imm14 (address)

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

Destination is limited to the following encodings.  Other values are undefined:

0x0: cdbk0

0x1: cdbk1

**Effect on flags: **

None

**Architecture specific behavior changes:**

On Schrodenberg, when using an immediate address, the entire address space cannot be accessed; only the lower 64KB.

**Description:**

The 128-bit source operand is copied to the destination 128-bit special register. The two 4-bit codebook registers (cdbk0/cdbk1) are the only currently supported destinations.

When used with a 14-bit immediate operand, the operand is a memory address, NOT data. It is scaled by a factor of two.  In other words, the lsb is implicitly 0 and 15 bits of address space are addressable.  

When used with a register-indirect address, the address must be 128-bit aligned.

When \[s1dsr\] is used as the source operand, the DSR may not be microthreaded.  It must either have length.  Length=0 operations will be a NOP just as any other length=0 vector op.

It is required for there to be one “safe” instruction between a LDCFG128 and any 4-bit instruction.

## LDCFG64 – Load 64-bit configuration register

**CASM assembler syntax:  **One source, One destination, no flag operands

\[pred\] \<cfg64dst\> = \<src1\_64\>

**Encoding:** 1srcdr

**Immediate encoding:**  imm14 (address)

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

Destination is limited to the following encodings.  Other values are undefined:

0x0: cbslct

**Effect on flags: **

None

**Architecture specific behavior changes:**

On Schrodenberg, when using an immediate address, the entire address space cannot be accessed; only the lower 64KB.

**Description:**

The 64-bit source operand is copied to the destination 64-bit special register. The 4-bit codebook select register (cbslct) is the only currently supported destination.

When used with a 14-bit immediate operand, the operand is a memory address, NOT data. It is scaled by a factor of two.  In other words, the lsb is implicitly 0 and all 15 bits of address space are addressable.  

When used with a register-indirect address, the address must be 64-bit aligned.

When used with an immediate address or any memory addressing other than register-indirect, the address must be 32-bit aligned. 

When \[s1dsr\] is used as the source operand, the DSR may not be microthreaded.  It must either have length=1 or be single-step.  Length=0 operations will be a NOP just as any other length=0 vector op.  If the DSR references memory, it uses a 64-bit operand size.

<br>

## LDDMAD – Load DMA descriptor

**CASM assembler syntax:  **One source, One destination, no flag operands

\[pred\] lddmad \<dmadr\> = \<src1\_\>

**Encoding:**** **1srcdr

**Immediate encoding:** imm14

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

The same opcode is used for TX and RX DMA descriptors.  Bit 3 of the destination differentiates the two.  txdmad0-txdmad3 should be encoded with destination ID 8-11.  rxdmad0-rxdmad3 should be encoded with destination ID 0-3.

**Effect on flags: **

None

**Architecture specific behavior changes:**

On Schrodenberg, when using an immediate address, the entire address space cannot be accessed; only the lower 64KB.

**Description:**

Loads a DMA descriptor from memory.

When used with a 14-bit immediate operand, the operand is a memory address, NOT data. It is scaled by a factor of two.  In other words, the lsb is implicitly 0 and 15.  

If a DSR is used for src1, and the newly loaded DMA descriptor is initially activated, any activate-on-terminate side effect from the DSR operand which activates a DMA thread is ignored.  Similarly, if the newly loaded DMA descriptor is initially unblocked and the DSR operand has an unblock-on-terminate side effect which unblocks a DMA thread, the side effect does not take place.

## LDDDS/LDS0DS/LDS1DS – Load DSR using 32-bit memory format

**CASM assembler syntax:  **One source, One destination, no flag operands

\[pred\] lddds \<dst\_dsr\> = \<src1\_32\>

\[pred\] mov32 \<dst\_dsr\> = \<src1\_32\> 

\[pred\] lds0ds \<s0\_dsr\> = \<src1\_32\>

\[pred\] mov32 \<s0\_dsr\> = \<src1\_32

\[pred\] lds1ds \<s1\_dsr\> = \<src1\_32\>

\[pred\] mov32 \<s1\_dsr\> = \<src1\_32\> 

**Encoding:**** 1srcdr**

**Immediate encoding:** imm14

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

**Effect on flags: **

None

**Architecture specific behavior changes:**

On Schrodenberg, when using an immediate address, the entire address space cannot be accessed; only the lower 64KB.

**Description:**

Loads a DSR from memory. The 32-bit format DSR is read from memory, converted to 64-bit format and written to the DSR register file.

When used with a 14-bit immediate operand, the operand is and address, NOT data. It is scaled by a factor of two.  In other words, the lsb is implicitly 0 and all 15 bits of address space are addressable.  

When src1 is a register indirect address, the address must be 32-bit aligned. 

When \[s1dsr\] is used as the source operand, the DSR may not be microthreaded.  It must either have length=1 or be single-step.  Length=0 operations will be a NOP just as any other length=0 vector op.  If the DSR references memory, it uses a 32-bit operand size.  The DSR may be a fabric vector, though that is not anticipated to be particularly useful.

<table>
  <thead>
    <tr>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="3"></td>
      <td colspan="3"></td>
      <td colspan="2"></td>
      <td></td>
      <td colspan="5"></td>
      <td colspan="4"></td>
      <td colspan="12"></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="3"></td>
      <td colspan="3"></td>
      <td colspan="2"></td>
      <td></td>
      <td colspan="5"></td>
      <td colspan="4"></td>
      <td colspan="12"></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td colspan="15"></td>
      <td colspan="4"></td>
      <td colspan="12"></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td colspan="15"></td>
      <td colspan="4"></td>
      <td colspan="12"></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td colspan="15"></td>
      <td colspan="4"></td>
      <td colspan="12"></td>
    </tr>
  </tbody>
</table>

he 32-bit memory format is:

<table>
  <thead>
    <tr>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="3"></td>
      <td colspan="3"></td>
      <td colspan="2"></td>
      <td></td>
      <td colspan="5"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="12"></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="3"></td>
      <td colspan="3"></td>
      <td colspan="2"></td>
      <td></td>
      <td colspan="5"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="12"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="16"></td>
      <td></td>
      <td colspan="2"></td>
      <td></td>
      <td colspan="12"></td>
    </tr>
  </tbody>
</table>

<table>
  <thead>
    <tr>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th colspan="2"></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="3"></td>
      <td colspan="3"></td>
      <td colspan="2"></td>
      <td></td>
      <td colspan="5"></td>
      <td colspan="4"></td>
      <td colspan="4"></td>
      <td colspan="9"></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="3"></td>
      <td colspan="3"></td>
      <td colspan="2"></td>
      <td></td>
      <td colspan="5"></td>
      <td colspan="4"></td>
      <td colspan="13"></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td colspan="15"></td>
      <td colspan="4"></td>
      <td colspan="13"></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td colspan="15"></td>
      <td colspan="4"></td>
      <td colspan="13"></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td colspan="15"></td>
      <td colspan="4"></td>
      <td colspan="13"></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td colspan="15"></td>
      <td colspan="4"></td>
      <td colspan="13"></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td colspan="15"></td>
      <td colspan="4"></td>
      <td colspan="13"></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td colspan="2"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="5"></td>
      <td colspan="4"></td>
      <td colspan="13"></td>
    </tr>
  </tbody>
</table>

All fields not present in the 32-bit format are cleared to 0 in the DSR with the following exceptions:

- Stride for 1-D vectors is set to 1
- For memory vector DSRs, “Unconditional address update” (bit 52) is set to 1.
- Bit 37 is set the same as the SS bit.  When SS==1, bit 37 is the unconditional length update control.  When SS===0, bit 37 is the Save-Address bit for memory vectors and unused for fabric vectors.
- Bit 47 of fabric vector DSRs (simd control) is set to 1 – unconstrained SIMD width.
- Bits 27:23 of input fabric vector DSRs (color for actvt/unblck on term-on-ctrl) is set to 0x1f.

## LDDWDS/LDS0WDS/LDS1DWS – Load DSR from memory

**CASM assembler syntax:  **One source, One destination, no flag operands

\[pred\] lddwds \<dst\_dsr\> = \<src1\_64\>

\[pred\] mov64 \<dst\_dsr\> = \<src1\_64\> // may be deprecated

\[pred\] lds0wds \<s0\_dsr\> = \<src1\_64\>

\[pred\] mov64 \<s0\_dsr\> = \<src1\_64\> // may be deprecated

\[pred\] lds1wds \<s1\_dsr\> = \<src1\_64\>

\[pred\] mov64 \<s1\_dsr\> = \<src1\_64\> // may be deprecated

**Encoding:**** **1srcdr

**Immediate encoding:** imm14

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

On Schrodinger, src1 may not be a register operand.  On Heisenberg, it may be any 64-bit GPR.

**Effect on flags: **

None

**Architecture specific behavior changes:**

On Schrodenberg, when using an immediate address, the entire address space cannot be accessed; only the lower 64KB.

**Description:**

Loads a DSR from memory. The 64-bit format DSR is read from the source operand and written to the DSR register file. 

When used with a 14-bit immediate operand, the operand is a memory address, NOT data. It is scaled by a factor of two.  In other words, the lsb is implicitly 0 and all 15 bits of address space are addressable.  

When used with a register indirect address, the address must be 64-bit aligned. 

When \[s1dsr\] is used as the source operand, the DSR may not be microthreaded.  It must either have length=1 or be single-step.  Length=0 operations will be a NOP just as any other length=0 vector op.  If the DSR references memory, it uses a 64-bit operand size.  The DSR may be a fabric vector, though that is not anticipated to be particularly useful.

## LDXDS – Load XDSR

**CASM assembler syntax:  **One source, One destination, no flag operands

\[pred\] ldxds \<xdsr\_dst\> = \<src1\_64\> 

\[pred\] mov64 \<xdsr\_dst\> = \<src1\_64\> // may be deprecated

**Encoding:**** **1srcdr

**Immediate encoding:** imm14

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

On Schrodinger, src1 may not be a GPR.  On Heisenberg, it can use any 64-bit GPR.

**Effect on flags: **

None

**Architecture specific behavior changes:**

On Schrodenberg, when using an immediate address, the entire address space cannot be accessed; only the lower 64KB.

**Description:**

A 64-bit value is loaded from the source operand and written to the destination register in the XDSR register file.

When used with a 14-bit immediate operand, the operand is a memory address, NOT data. It is scaled by a factor of two.  In other words, the lsb is implicitly 0 and all 15 bits of address space are addressable.  

When used with a register indirect address, the address must be 64-bit aligned. 

When \[s1dsr\] is used as the source operand, the DSR may not be microthreaded.  It must either have length=1 or be single-step.  Length=0 operations will be a NOP just as any other length=0 vector op.  If the DSR references memory, it uses a 64-bit operand size.  The DSR may be a fabric vector, though that is not anticipated to be particularly useful.

There must be at least 4 “safe” instructions (see section **Error! Reference source not found.**) after executing this instruction before executing an instruction which uses the XDSR.  Alternatively, if the DSR which references the XDSR is loaded after the LDXDS instruction, the hardware interlock on the use of the DSR will also protect the LDXDS instruction.  Note that the protection from a DSR load does not apply if a CPDS instruction is used to load the DSR; either a memory-mapped write or a LDDS instruction must be used.

## LT16/LT32 – signed 16/32 bit integer compare for less than

**CASM assembler syntax:  **Compare

lt16 \<src0\_16\>, \<src1\_16\>

lt16 \<dst16\> = \<src0\_16\>, \<src1\_16\>

lt16\[.and|.or\] \<pdst\> = \<src0\_16\>, \<src1\_16\>, \<psrc\>

lt32 \<src0\_32\>, \<src1\_32\>

lt32 \<dst32\> = \<src0\_32\>, \<src1\_32\>

lt32\[.and|.or\] \<pdst\> = \<src0\_32\>, \<src1\_32\>, \<psrc\>

**Encoding:** 2src

**Immediate encoding:** Integer

**SIMD exec****u****tion:** SIMD-8 (LT16); SIMD-4 (LT32)

**Encoding restrictions:** None

**Effect on flags: **

	Flags set to result of compare

**Description:**

```text
res = (src0 < src1) // comparison is signed
if (AND type)
    res = psrc & cmp_res
else
    res = psrc | cmp_res 
if ((arch == Schrodinger) && dest_vld && dest_is_fabric){
	 // for Schrodinger hardware indexed transmit state machine.  See Section Error! Reference source not found. and Error! Reference source not found..
    dest = src0;
    fab_ctrl = flag;  // For 32-bit, both halfwords are marked ctrl.
} else if (dest_vld) {
    if (LT16)
		Dest = res ? 0xffff : 0;
	  Else
		Dest = res ? 0xffffffff : 0
} else {
    pdst0 = res
    If (dual_destination) {
         if (AND type)
            pdst1 = psrc & !cmp_res
         else
            pdst1 = psrc | ~cmp_res
     }
```

}     	     

This is an integer compare operation.  FLTH/FLTS should be used for floating point compare which differ in zero and NaN handling.

Scalar operations set C-flags. Vector operations set V-flags.

## LT64 – signed 64-bit integer compare for less than

**CASM assembler syntax:  **Compare

lt64 \<src0\_64\>, \<src1\_64\>

lt64 \<dst64\> = \<src0\_64\>, \<src1\_64\>

lt64\[.and|.or\] \<pdst\> = \<src0\_64\>, \<src1\_64\>, \<psrc\>

**Encoding:** 2src, 2srci12

**Immediate encoding:** Integer

**SIMD exec****u****tion:** SIMD-2

**Encoding restrictions:** None

**Effect on flags: **

	Flags set to result of compare

**Description:**

```text
res = (src0 < src1) // comparison is signed
if (AND type)
    res = psrc & cmp_res
else
    res = psrc | cmp_res 
if (dest_vld) {
    Dest = res ? 0xffffffff_ffffffff : 0;
} else {
    pdst0 = res
    If (dual_destination) {
         if (AND type)
            pdst1 = psrc & !cmp_res
         else
            pdst1 = psrc | ~cmp_res
     }
```

}     	     

This is an integer compare operation.  FLTD should be used for floating point compare which differ in zero and NaN handling.

Scalar operations set C-flags. Vector operations set V-flags.

<br>

## LTE16/LTE32 – signed 16/32 bit integer compare for less than or equal

**CASM assembler syntax:  **Compare

lte16 \<src0\_16\>, \<src1\_16\>

lte16 \<dst16\> = \<src0\_16\>, \<src1\_16\>

lte16\[.and|.or\] \<pdst\> = \<src0\_16\>, \<src1\_16\>, \<psrc\> 

lte32 \<src0\_32\>, \<src1\_32\>

lte32 \<dst32\> = \<src0\_32\>, \<src1\_32\>

lte32\[.and|.or\] \<pdst\> = \<src0\_32\>, \<src1\_32\>, \<psrc\>

**Encoding:** 2src

**Immediate encoding:** Integer

**SIMD exec****u****tion:** SIMD-8 (LTE16); SIMD-4 (LTE32)

**Encoding restrictions:** None

**Effect on flags: **

	Flags set to result of compare

**Description:**

```text
res = (src0 <= src1) // comparison is signed
if (AND type)
    res = psrc & cmp_res
else
    res = psrc | cmp_res 
if ((arch == Schrodinger) && dest_vld && dest_is_fabric){
	 // for Schrodinger hardware indexed transmit state machine.  See Section Error! Reference source not found. and Error! Reference source not found..
    dest = src0;
    fab_ctrl = flag;  // For 32-bit, both halfwords are marked ctrl.
} else if (dest_vld) {
    if (LTE16)
		Dest = res ? 0xffff : 0;
	  Else
		Dest = res ? 0xffffffff : 0
} else {
    pdst0 = res
    If (dual_destination) {
         if (AND type)
            pdst1 = psrc & !cmp_res
         else
            pdst1 = psrc | !cmp_res
     }
```

}     	     

This is an integer compare operation.  FLTEH/FLTES should be used for floating point compare which differ in zero and NaN handling.

Scalar operations set C-flags. Vector operations set V-flags.

## LTE64 – signed 64-bit integer compare for less than or equal

**CASM assembler syntax:  **Compare

lte64 \<src0\_64\>, \<src1\_64\>

lte64 \<dst64\> = \<src0\_64\>, \<src1\_64\>

lte64\[.and|.or\] \<pdst\> = \<src0\_64\>, \<src1\_64\>, \<psrc\>

**Encoding:** 2src, 2src-imm12

**Immediate encoding:** Integer

**SIMD exec****u****tion:** SIMD-2

**Encoding restrictions:** None

**Effect on flags: **

	Flags set to result of compare

**Description:**

```text
res = (src0 <= src1) // comparison is signed
if (AND type)
    res = psrc & cmp_res
else
    res = psrc | cmp_res 
if (dest_vld) {
    Dest = res ? 0xffffffff_ffffffff : 0;
} else {
    pdst0 = res
    If (dual_destination) {
         if (AND type)
            pdst1 = psrc & !cmp_res
         else
            pdst1 = psrc | !cmp_res
     }
```

}     	     

This is an integer compare operation.  FLTED should be used for floating point compare which differ in zero and NaN handling.

Scalar operations set C-flags. Vector operations set V-flags.

<br>

## LTU16/LTU32 – unsigned 16/32 bit integer compare for less than

**CASM assembler syntax:  **Compare

ltu16 \<src0\_16\>, \<src1\_16\>

ltu16 \<dst16\> = \<src0\_16\>, \<src1\_16\>

ltu16\[.and|.or\] \<pdst\> = \<src0\_16\>, \<src1\_16\>, \<psrc\> 

ltu32\<src0\_32\>, \<src1\_32\>

ltu32 \<dst32\> = \<src0\_32\>, \<src1\_32\>

ltu32\[.and|.or\] \<pdst\> = \<src0\_32\>, \<src1\_32\>, \<psrc\>

**Encoding:** 2src

**Immediate encoding:** Integer

**SIMD exec****u****tion:** SIMD-8 (LTU16); SIMD-4 (LTU32)

**Encoding restrictions:** None

**Effect on flags: **

	Flags set to result of compare

**Description:**

```text
res = (src0 < src1) // comparison is unsigned
if (AND type)
    res = psrc & cmp_res
else
    res = psrc | cmp_res 
if ((arch == Schrodinger) && dest_vld && dest_is_fabric){
	 // for Schrodinger hardware indexed transmit state machine.  See Section Error! Reference source not found. and Error! Reference source not found..
    dest = src0;
    fab_ctrl = flag;  // For 32-bit, both halfwords are marked ctrl.
} else if (dest_vld) {
    if (LTU16)
		Dest = res ? 0xffff : 0;
	  Else
		Dest = res ? 0xffffffff : 0
} else {
    pdst0 = res
    If (dual_destination) {
         if (AND type)
            pdst1 = psrc & !cmp_res
         else
            pdst1 = psrc | !cmp_res
     }
```

}         

Scalar operations set C-flags. Vector operations set V-flags.

## LTU64 – Unsigned 64-bit integer compare for less than

**CASM assembler syntax:  **Compare

ltu64\<src0\_64\>, \<src1\_64\>

ltu64 \<dst64\> = \<src0\_64\>, \<src1\_64\>

ltu64.and|.or\] \<pdst\> = \<src0\_64\>, \<src1\_64\>, \<psrc\>

**Encoding:** 2src, 2src-imm12

**Immediate encoding:** Integer

**SIMD exec****u****tion:** SIMD-2

**Encoding restrictions:** None

**Effect on flags: **

	Flags set to result of compare

**Description:**

```text
res = (src0 < src1) // comparison is unsigned
if (AND type)
    res = psrc & cmp_res
else
    res = psrc | cmp_res 
if (dest_vld) {
    Dest = res ? 0xffffffff_ffffffff : 0;
} else {
    pdst0 = res
    If (dual_destination) {
         if (AND type)
            pdst1 = psrc & !cmp_res
         else
            pdst1 = psrc | !cmp_res
     }
```

}         

Scalar operations set C-flags. Vector operations set V-flags.

<br>

## LTEU16/LTEU32 – unsigned 16/32 bit integer compare for less than or equal

**CASM assembler syntax:  **Compare

lteu16 \<src0\_16\>, \<src1\_16\>

lteu16 \<dst16\> = \<src0\_16\>, \<src1\_16\>

lteu16\[.and|.or\] \<pdst\> = \<src0\_16\>, \<src1\_16\>, \<psrc\> 

lteu32\<src0\_32\>, \<src1\_32\>

lteu32 \<dst32\> = \<src0\_32\>, \<src1\_32\>

lteu32\[.and|.or\] \<pdst\> = \<src0\_32\>, \<src1\_32\>, \<psrc\>

**Encoding:** 2src

**Immediate encoding:** Integer

**SIMD exec****u****tion:** SIMD-8 (LTEU16); SIMD-4 (LTEU32)

**Encoding restrictions:** None

**Effect on flags: **

	Flags set to result of compare

**Description:**

```text
res = (src0 <= src1) // comparison is unsigned
if (AND type)
    res = psrc & cmp_res
else
    res = psrc | cmp_res 
if ((arch == Schrodinger) && dest_vld && dest_is_fabric){
	 // for Schrodinger hardware indexed transmit state machine.  See Section Error! Reference source not found. and Error! Reference source not found..
    dest = src0;
    fab_ctrl = flag;  // For 32-bit, both halfwords are marked ctrl.
} else if (dest_vld) {
    if (LTEU1616)
		Dest = res ? 0xffff : 0;
	  Else
		Dest = res ? 0xffffffff : 0
} else {
    pdst0 = res
    If (dual_destination) {
         if (AND type)
            pdst1 = psrc & !cmp_res
         else
            pdst1 = psrc |!~cmp_res
     }
```

}     	     

Scalar operations set C-flags. Vector operations set V-flags.

## LTEU64 – Unsigned 64-bit integer compare for less than or equal

**CASM assembler syntax:  **Compare

lteu64\<src0\_64\>, \<src1\_64\>

lteu64 \<dst64\> = \<src0\_64\>, \<src1\_64\>

lteu64.and|.or\] \<pdst\> = \<src0\_64\>, \<src1\_64\>, \<psrc\>

**Encoding:** 2src, 2src-imm12

**Immediate encoding:** Integer

**SIMD exec****u****tion:** SIMD-2

**Encoding restrictions:** None

**Effect on flags: **

	Flags set to result of compare

**Description:**

```text
res = (src0 <= src1) // comparison is unsigned
if (AND type)
    res = psrc & cmp_res
else
    res = psrc | cmp_res 
if (dest_vld) {
    Dest = res ? 0xffffffff_ffffffff : 0;
} else {
    pdst0 = res
    If (dual_destination) {
         if (AND type)
            pdst1 = psrc & !cmp_res
         else
            pdst1 = psrc | !cmp_res
     }
```

}         

Scalar operations set C-flags. Vector operations set V-flags.

## MERGE64 – Merge two 32-bit operands to a 64-bit destination

**CASM assembler syntax:** Two source, no flag operands

\[pred\] merge \<dst64\> = \<src0\_32\>, \<src1\_

**Encoding:** 2src

**Immediate encoding:** Integer

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

None

**Effect on flags: **

None

**Description:**

```text
	Dst64 = {src0_32, src1_32}
```

## MERGE8 – Merge two 8-bit pairs a 32-bit destination

**CASM assembler syntax:** Two source, no flag operands

\[pred\] merge8 \<dst\_fp8\_quad\> = \<src0\_fp8\_pair\>, \<src1\_fp8\_pair\>

**Encoding:** 2src

**Immediate encoding:** Floating point. The FP8 immediate will be replicated on both halves of the operand.

FP8e5 format is always used when decoding the 4-bit immediate to an 8-bit immediate.  This means that if the data is intended to be used in an FP8E4 context, the immediate value encoded will be incorrect except for +/-0.0 and +/-2.0 unless adjustments are made at assembly time.  See section 4.1 for more details.

**SIMD exec****u****tion:** SIMD-4

**Encoding restrictions: **

None

**Effect on flags: **

None

**Description:**

```text
	Dst32 = {src0_16[15:8], src1_16[15:8], src0_16[7:0], src1_16[7:0]}
```

## MODINC16 – Modulo increment, 16-bit

**CASM assembler syntax:**  Two source, optional flag destination

\[pred\] modinc16\[.nf\] \<dst16\> = \<src0\_16\>, \<src1\_16\>

modinc16\[.f\] \<dst16\> = \<src0\_16\>, \<src1\_16\>

**Encoding:** 2src, 2src-imm12 (flag-setting version only)

**Immediate encoding:**** **Integer

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions:** None

**Effect on flags:** flag can be set on modulo wraparound

**Description:**

```text
wraparound = src0 == src1
if (wraparound)
	dest = 0
else
   dest = src0 + 1
if (flag_setting) {
	flag = wraparound
  
  // Note: See Schrodinger PRM for additional syntax options to control flag behavior.
  // The default syntax uses “unconditional-true” for source flag, AND-mode, and p0 as dest
  // flag.
	if (AND_type) {
	    pdst0 = psrc & flag
	} else {
	    pdst0 = psrc | flag
	}
	if (dual_destination) {
     if (AND type)
        pdst1 = psrc & !flag
     else
        pdst1 = psrc | !flag
   }
}

```

Both sources and the destination are 16-bit integers.  If the two source operands are equal, the destination is set to zero and the optional flag destination is set to 1.  Otherwise, the destination is set to src0 + 1 and the optional flag destination set to zero.

## MOVO64 – Move 64-bit data with immediate DSR index

**CASM assembler syntax:  **Two source, no flag operands

\[pred\] movo64 \<dst64\> = \<src64\>, imm6/7

**Encoding:**** **1src0/1src1

For 1src0 encoding, a 6-bit immediate is in instruction bits 11:6.  For 1src1, a 5-bit immediate is in bits 16:12.  In both cases the immediate is scaled by a factor of four and sign extended to 15 bits.  For assembler syntax, the imm6/7 in the source code should already include the scale factor; the assembler will correctly encode it.

**Immediate encoding:**  integer

**SIMD exec****u****tion:** SIMD-4

**Encoding restrictions:**

Src1 immediate and SP-indexed is not allowed.  (use mov64 instead)

Destination SP-indexed or SP-push is not allowed.

**Effect on flags: **

None

**Description:**

This instruction is the same as an imov64.nf instruction except that imm6/7 is used as the index for DSR operands rather than R4.  In order to be useful either the source or destination operand should be a 1-D or 4-D memory vector with the WI bit set.  The primary anticipated usage is for scalar base+constant\_offset addressing.  In that situation, a normal-mode or microthread-mode 1-D memory vector with the base address in the DSR’s address field, length=1 and WI=1 should be used.  If this instruction is used with any DSR type other than 1-D and 4-D, or the WI bit is not set in the DSR.  It will be no different from an imov64.nf instruction.

If the source operand is in fabric-index mode, the immediate offset from the instruction is ignored and the index used for the destination operand is the fabric index (scaled by a factor of 4 if index scaling is enabled.)

## NOT64 – 64-bit Bitwise NOT

**CASM assembler syntax:  **One source, One destination, no flag operands

\[pred\] not64 \<dst64\> = \<src64\>

**Encoding:**** **1src0/1src1

**Immediate encoding:** Integer

**SIMD exec****u****tion:** SIMD-2

**Encoding restrictions: **

None

**Effect on flags: **

None

**Description:**

```text
dst = ~src
```

## OR64– 64-bit bitwise OR

**CASM assembler syntax:  **Two source, no flag operands

\[pred\] or64 \<dst32\> = \<src0\_64\>, \<src1\_64\>

**Encoding:**** **2src, 2src-imm12

**Immediate encoding:** Integer

**SIMD exec****u****tion:** SIMD-2

**Encoding restrictions: **

None

**Effect on flags: **

None

**Description:**

```text
Dst = src0 | src1
```

## PACK8 – Pack two 8-bit values from 16 bit source pair to 16 bits

**CASM assembler syntax:** Two source, no flag operands

\[pred\] pack8 \<dst16\> = \<src\_32\>

**Encoding:** 1srcx

**Immediate encoding:** Floating point. The FP8 immediate will be replicated on both src\_32\[23:16\] and src\_32\[7:0\].

**SIMD exec****u****tion:** SIMD-4

**Encoding restrictions: **

None

**Effect on flags: **

None

**Description:**

```text
	Dst16 = {src_32[23:16], src_32[7:0]}
```

## PFCTL – Prefetcher Control

**CASM assembler syntax:  **

pfctl \<imm9\>

**Encoding:**** **1src1

**Immediate encoding:** integer

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

The destination type must be \<None\>.

	Source 1 operand must be an immediate.

	No predicate is allowed.

**Effect on flags: **

None

**Description:**

```text
If (imm9 & 1)
	Set_prefetch_mode((imm9 >> 1) & 7)
If (imm9 & 0x10)
	Flush_icache_and_prefetch()
// Heisenberg only:
If (imm9 & 0x20)
	Flush_memory_writes()
```

This instruction can be used to change the prefetch mode (See section **Error! Reference source not found.**).  The new mode remains in effect until changed again by either a new task start or another pfctl instruction.

This instruction can also be used to flush the icache, which may be required if self-modifying code is used.

On Heisenberg, pfctl can be used to flush all writes.  This will completely drain the pipeline downstream from the fetch stage and then wait for any pending writes to be committed to memory before allowing future instructions to advance beyond the fetch stage.  If using this to flush writes for self-modifying code, a second pfctl instruction must follow this one which flushes the icache and prefetcher.  If the two operations are combined in a single pfctl instruction there is no guarantee that self-modifying code will work since the prefetch/icache flush takes place first, and then the write flush.

## PLOG/PAND/POR/PXOR/PNAND/PNOR/PXNOR/PNOT– Predicate logical instructions

**CASM assembler syntax:  **One source

\[pred\] plog \<dst16\> = \<src16\>

plog\[.and|.or\] \<pdst\> = \<src16\>, \<psrc\>

\[pred\] pand \<dst16\> = \<psrc0\>, \<psrc1\>

pand\[.and|.or\] \<pdst0\> \[, \<pdst1\>\] = \<psrc0\>, \<psrc1\> \[, psrc2\]

\[pred\] por \<dst16\> = \<psrc0\>, \<psrc1\>

por\[.and|.or\] \<pdst0\> \[, \<pdst1\>\] = \<psrc0\>, \<psrc1\> \[, psrc2\]

\[pred\] pxor \<dst16\> = \<psrc0\>, \<psrc1\>

pxor\[.and|.or\] \<pdst0\> \[, \<pdst1\>\] = \<psrc0\>, \<psrc1\> \[, psrc2\]

\[pred\] pnand \<dst16\> = \<psrc0\>, \<psrc1\>

pnand\[.and|.or\] \<pdst0\> \[, \<pdst1\>\] = \<psrc0\>, \<psrc1\> \[, psrc2\]

\[pred\] pnor \<dst16\> = \<psrc0\>, \<psrc1\>

pnor\[.and|.or\] \<pdst0\> \[, \<pdst1\>\] = \<psrc0\>, \<psrc1\> \[, psrc2\]

\[pred\] pxnor \<dst16\> = \<psrc0\>, \<psrc1\>

pxnor\[.and|.or\] \<pdst0\> \[, \<pdst1\>\] = \<psrc0\>, \<psrc1\> \[, psrc2\]

\[pred\] pnot \<dst16\> = \<psrc0\>

pnot\[.and|.or\] \<pdst0\> \[, \<pdst1\>\] = \<psrc0\> \[, psrc2\]

\[pred\] pcopy \<dst16\> = \<psrc0\>

pcopy\[.and|.or\] \<pdst0\> \[, \<pdst1\>\] = \<psrc0\> \[, psrc2\]

**Encoding:**** **1src0/1src1

**Immediate encoding:** Integer

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

All listed instructions use the same opcode.  The pand/por/pxor/pnand/pnor/pxnor/pnot/pcopy instructions are plog instructions with an immediate src1; the assembler encodes the immedate to achieve the appropriate result.

**Effect on flags: **

Flags are set according to the operation only when the destination type is flags.

**Description:**

The operands for a logical operand performed on the **scalar** predicates are encoded in src1.  Bits 2:0 encode predicate src0; bits 5:3 encode predicate src1.  Both use the same encodings:

	000 = p0

	001 = p1

	010 = p2

	011 = unconditionally true

100 = !p0

	101 = !p1

	110 = !p2

	111 = unconditionally false.

Bits 8:6 encode the operation:

	000 = and

	001 = or

	010 = xor

	011 = xor

	100 = nand

	101 = nor

	110 = xnor

	111 = xnor

If the destination is flags, any of the usual special flag setting features can be used.  In this case \<psrc2\> comes from the predicate source field of the instruction.  See the Schrodinger PRM for additional flag-setting syntax.  When using **.and/.or **type destinations, this allows more complex logical functions (e.g. a 3-input AND).

If the destination is not flags, it is set to all-1’s if the result of the operation is true; otherwise all zeros.

```text
flag = get_op(src1)(psrc0, psrc1)
if (flag_setting) {
	if (AND_type) {
	    pdst0 = psrc2 & flag
	} else {
	    pdst0 = psrc2 | flag
	}
	if (dual_destination) {
     if (AND type)
        pdst1 = psrc2 & !flag
     else
        pdst1 = psrc2 | !flag
   }
} else {
	Dst16 = flag ? 0xffff : 0
}
```

Note that \<psrc0\> and \<psrc1\> are **always** scalar predicates.  When used with a flag destination, it is permissble to use DSR operands with the VF bit set in order to use vflags for \<pdst0/1\> and \<psrc2\> .

```text

```

## QAVAIL – Calculate number of empty words remaining in FIFO

**CASM assembler syntax:  **One source, One destination, no flag operands

\[pred\] qavail \<dst16\> = \[s1dsr\]

**Encoding:**** **1src1

**Immediate encoding:** N/A

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

The src1 type field of the instruction is ignored.  The src1 operand is always \[s1dsr\] and must be a FIFO-type DSR.

This instruction shares an opcode with QFULL and is differentiated by the destination type.

**Effect on flags: **

None

**Description:**

The number of 16-bit words which can be pushed into the FIFO before it becomes full is calculated and written to the destination.

For purposes of determining instruction length, instruction mode (microthread, single step, vector step, or normal mode), or vector predication, the source operand is treated as if it were scalar (i.e. as if it were a GPR).

On Heisenberg, when used with a DMA FIFO DSR, it is the RX DMA engine’s FIFO which is tested.  The FIFO write pointer used for the calculation is the shadow address pointer which may be behind the actual FIFO write pointer when the DMA engine has issued memory write requests, but those writes are not yet completed.  

This instruction cannot be used with TX DMA FIFOs or with DMA FIFOs in buffer mode.

On Schrodenberg, the result may require more than 16 bits to represent.  In this case, the result will be saturated to 0xffff.

<br>

## QDEPTH – Calculate number of words remaining in FIFO

**CASM assembler syntax:  **One source, One destination, no flag operands

 \[pred\] qdepth \<dst16\> = \[s1dsr\]

**Encoding:**** **1src1

**Immediate encoding:** N/A

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

The src1 type field of the instruction is ignored.  The src1 operand is always \[s1dsr\] and must be a FIFO-type DSR.

This instruction shares an opcode with QEMPTY and is differentiated by the destination type.

**Effect on flags: **

None

**Description:**

The number of 16-bit words in the FIFO is calculated and written to the destination.

For purposes of determining instruction length, instruction mode (microthread, single step, vector step, or normal mode), or vector predication, the source operand is treated as if it were scalar (i.e. as if it were a GPR).

On Heisenberg, when used with a DMA FIFO DSR, it is the RX DMA engine’s FIFO which is tested.  The FIFO write pointer used for the calculation is the shadow address pointer which may be behind the actual FIFO write pointer when the DMA engine has issued memory write requests, but those writes are not yet completed.  

This instruction cannot be used with TX DMA FIFOs or with DMA FIFOs in buffer mode.

On Schrodenberg, the result may require more than 16 bits to represent.  In this case, the result will be saturated to 0xffff.

## QEMPTY – Test for FIFO (queue) empty

**CASM assembler syntax:  **Queue Test

qempty\[.and|.or\]  \[s1dsr\], imm7 // pdst0 is implicitly c0/p0

qempty\[.and|.or\] \<pdst0\> \[, \<pdst1\>\] =  \[s1dsr\], imm7 \[, \<psrc\>\]

**Encoding:**** **queue test (variant of 1src1)

**Immediate encoding:** N/A

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

Destination type should be set to FLAGS. (This opcode is used for QDEPTH when other destination types are used). 

The src1 type field of the instruction is ignored.  The src1 operand is always \[s1dsr\] and must be a FIFO-type DSR.

Bits 16:10 of the instruction encode imm7.  Note that two of these bits are normally the src1 type field.

**Effect on flags: **

Flag  based on queue status

**Description:**

```text
flag = (FIFO_depth(src1) <= imm7;
// Note: See section Error! Reference source not found. for additional syntax options to control flag behavior. The default
// syntax uses “unconditional-true” for source flag, AND-mode, and p0 as dest flag.
If (AND_type) {
   pdst0 = psrc & flag
} else {
   pdst0 = psrc | flag
}
if (dual_destination) {
  if (AND type)
     pdst1 = psrc & !flag
  else
     pdst1 = psrc | !flag
}
```

The number of 16-bit words in the FIFO is calculated.  If it is less than or equal to imm7, the flag result is set to true; otherwise the flag result is set to false.

For purposes of determining instruction length, instruction mode (microthread, single step, vector step, or normal mode), or vector predication, the source operand is treated as if it were scalar (i.e. as if it were a GPR).

On Heisenberg, when used with a DMA FIFO DSR, it is the RX DMA engine’s FIFO which is tested.  The FIFO write pointer used for the calculation is the shadow address pointer which may be behind the actual FIFO write pointer when the DMA engine has issued memory write requests, but those writes are not yet completed.  

This instruction cannot be used with TX DMA FIFOs or with DMA FIFOs in buffer mode.<br>

## QFULL – Test for FIFO (queue) full

**CASM assembler syntax:  ****Queue Test**

qfull\[.and|.or\]  \[src1dsr\], imm7 // pdst0 is implicitly c0/p0

qfull\[.and|.or\]  \<pdst0\> \[, \<pdsr1\>\] = \[src1dsr\], imm7

**Encoding:**** **queue test (variant of 1src1)

**Immediate encoding:** N/A

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

Destination type should be set to FLAGS. (This opcode is used for QAVAIL when other destination types are used). 

The src1 type field of the instruction is ignored.  The src1 operand is always \[s1dsr\] and must be a FIFO-type DSR.

Bits 16:10 of the instruction encode imm7.  Note that two of these bits are normally the src1 type field.

**Effect on flags: **

Flag  based on queue status

**Description:**

```text
flag = (FIFO_avail(src1) <= imm7;
// Note: See section Error! Reference source not found. for additional syntax options to control flag behavior. The default
// syntax uses “unconditional-true” for source flag, AND-mode, and p0 as dest flag.
if (AND_type) {
   pdst0 = psrc & flag
} else {
   pdst0 = psrc | flag
}
if (dual_destination) {
  if (AND type)
     pdst1 = psrc & !flag
  else
     pdst1 = psrc | !flag
}
```

The number of words which can be pushed before the FIFO becomes full is calculated.  If it is less than or equal to imm7, the flag result is set to true; otherwise the flag result is set to false.

For purposes of determining instruction length, instruction mode (microthread, single step, vector step, or normal mode), or vector predication, the source operand is treated as if it were scalar (i.e. as if it were a GPR).

On Heisenberg, when used with a DMA FIFO DSR, it is the RX DMA engine’s FIFO which is tested.  The FIFO write pointer used for the calculation is the shadow address pointer which may be behind the actual FIFO write pointer when the DMA engine has issued memory write requests, but those writes are not yet completed.  

This instruction cannot be used with TX DMA FIFOs or with DMA FIFOs in buffer mode.

## SAR32 – shift 32-bit integer arithmetic right

**CASM assembler syntax:  **Two source, optional flag destination

\[pred\] sar32.nf \<dst32\> = \<src0\_32\>, \<src1\_16\> 

sar32 \<dst32\> = \<src0\_32\>, \<src1\_16\>

**Encoding:**** **2src-imm5

**Immediate encoding:** integer

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

Immediate shift counts are unsigned, with range 0-31.

Immediate operands are 5 bits.  Bit 4 of the imm5 shift count comes from the lsb of the opcode field.

**Effect on flags: **

Lsb of result is copied to flags.

**Description:**

```text
dst = src0 >> src1[4:0] // Arithmetic shift; sign bit of src0 is copied to <shift_cnt> msbs.
flag = dst[0]
// Note: See section Error! Reference source not found. for additional syntax options to control flag behavior. The default
// syntax uses “unconditional-true” for source flag, AND-mode, and p0 as dest flag.
if (flag_setting) {
	if (AND_type) {
	    pdst0 = psrc & flag
	} else {
	    pdst0 = psrc | flag
	}
	if (dual_destination) {
     if (AND type)
        pdst1 = psrc & !flag
     else
        pdst1 = psrc | !flag
   }
}
```

<br>

## SENCD16X1 – Encode 16x1 data for hardware indexed transmit state machine

**CASM assembler syntax:  **

	\[pred\] sencd16x1 \[ddsr\] = \<src16\>

**Encoding:**** **1src0/1src1

**Immediate encoding:** floating point

**SIMD exec****u****tion:** SIMD-8

**Encoding restrictions: **

Destination must be a 1-D or multi-D fabric vector.  The fabric vector may not set ctrl, sideband advance, or sideband reset.

The destination size is considered to be 16 bits for purposes of decoding the overlaid index/ctrl bits in the output fabric DSR when the SIMD-control bit is set to SIMD-one.

**Effect on flags: **

None

**Description:**

This instruction can be used only in conjunction with the transmit state machine operating in 16x1 sparse hw-indexed mode.

The src operand is compared to floating point zero.  If it is +/-0, then the word is marked to be dropped by the transmit state machine.  Otherwise it is marked to be passed.  In both cases, the source operand is sent unmodified to the destination.

Marking of pass/drop is done using the ctrl bit which is passed through the output queue as metadata for each word pushed.  This is not externally visible unless the output queue contents are read out for debug, or if the instruction were illegally used without the transmit state machine.   Ctrl==1 is used to mark drop.

## SENCD16X2– Encode 16x2 data for hardware indexed transmit state machine

**CASM assembler syntax:  **

	\[pred\] sencd16x2 \[ddsr\] = \<src16\_pair\>

**Encoding:**** **1src0/1src1

**Immediate encoding:** 16-bit floating-point.  The FP16 immediate value is replicated on both halves of src16\_pair.

**SIMD exec****u****tion:** SIMD-4

**Encoding restrictions: **

Destination must be a 1-D or multi-D fabric vector.  The fabric vector may not set ctrl, sideband advance, or sideband reset.

The destination size is considered to be 32 bits for purposes of decoding the overlaid index/ctrl bits in the output fabric DSR when the SIMD-control bit is set to SIMD-one.

**Effect on flags: **

None

**Description:**

This instruction can be used only in conjunction with the transmit state machine operating in 16x2 sparse hw-indexed mode.

The src operand is 32 bits for purposes of address calculation, but each 16-bit half it processed independently.  Both are  compared to floating point zero.  Depending on the results of the comparison, a sequence is constructed as follows:

- If src16\_pair\[15:0\] is not floating point zero, it is pushed to the output queue
- Then, If src16\_pair\[31:16\] is not floating point zero, it is pushed to the output queue
- If both halves are floating point 0, then src16\_pair\[15:0\] is pushed to the output queue

The ctrl and sideband advance metadata which is pushed with each word is used to communicate what has been pushed to the transmit state machine.  The first word pushed will have the ctrl and sideband advance bits encoded as follows:

- None valid: ctrl=0, sb-adv=0
- Word 0 only valid (non-zero): ctrl = 0; sb\_adv = 1
- Word 1 only valid (non-zero): ctrl = 1; sb\_adv = 0
- Both valid: ctrl=1; sb\_adv = 1

The second word, if any, will have metadata which is a copy of the first word’s metadata.

This metadata is not externally visible unless the output queue contents are read out for debug, or if the instruction were illegally used without the transmit state machine. 

## SENCD16X4– Encode 16x4 data for hardware indexed transmit state machine

**CASM assembler syntax:  **

	\[pred\] sencd16x4 \[ddsr\] = \<src16\_quad\>

**Encoding:**** **1src0/1src1

**Immediate encoding:** 16-bit floating-point.  The FP16 immediate value is replicated on all four elements of src16\_quad.

**SIMD exec****u****tion:** SIMD-2

**Encoding restrictions: **

Destination must be a 1-D or multi-D fabric vector.  The fabric vector may not set ctrl, sideband advance, or sideband reset.

The destination size is considered to be 64 bits for purposes of decoding the overlaid index/ctrl bits in the output fabric DSR when the SIMD-control bit is set to SIMD-one.

**Effect on flags: **

None

**Description:**

This instruction can be used only in conjunction with the transmit state machine operating in 16x4 sparse hw-indexed mode.

The src operand is 64 bits for purposes of address calculation, but each 16-bit slice it processed independently.  All four are  compared to floating point zero.  Depending on the results of the comparison, a sequence is constructed as follows:

- If src16\_pair\[15:0\] is not floating point zero, it is pushed to the output queue
- Then, If src16\_pair\[31:16\] is not floating point zero, it is pushed to the output queue
- Then, If src16\_pair\[47:32\] is not floating point zero, it is pushed to the output queue
- Then, If src16\_pair\[63:48\] is not floating point zero, it is pushed to the output queue
- If all four words are floating point 0, then src16\_pair\[15:0\] is pushed to the output queue

The ctrl, sideband advance, and sideband reset metadata which is pushed with each word is used to communicate what has been pushed to the transmit state machine.  The first and second word encodings are shown in the table below.  The third and fourth words, if present, will always have metadata which is a copy of the second word’s metadata.

| Data valid (non-zero) bits\[3:0\] | Word 0 ctrl | Word 0 sb\_adv | Word 0 sb\_rst | Word 1 ctrl | Word 1 sb\_adv | Word 1 sb\_rst |
| --- | --- | --- | --- | --- | --- | --- |
| 0000 | 1 | 1 | 1 | N/A | N/A | N/A |
| 0001 | 0 | 0 | 0 | N/A | N/A | N/A |
| 0010 | 0 | 0 | 1 | N/A | N/A | N/A |
| 0100 | 0 | 1 | 0 | N/A | N/A | N/A |
| 1000 | 0 | 1 | 1 | N/A | N/A | N/A |
| All others | 1 | 0 | vld\[3\] | vld\[2\] | vld\[1\] | vld\[0\] |

This metadata  is not externally visible unless the output queue contents are read out for debug, or if the instruction were illegally used without the transmit state machine. 

## SENCD32X1– Encode 32x1 data for hardware indexed transmit state machine

**CASM assembler syntax:  **

	\[pred\] sencd32x1 \[ddsr\] = \<src32\>

**Encoding:**** **1src0/1src1

**Immediate encoding:** floating point

**SIMD exec****u****tion:** SIMD-4

**Encoding restrictions: **

Destination must be a 1-D or multi-D fabric vector.  The fabric vector may not set ctrl, sideband advance, or sideband reset.

The destination size is considered to be 32 bits for purposes of decoding the overlaid index/ctrl bits in the output fabric DSR when the SIMD-control bit is set to SIMD-one.

**Effect on flags: **

None

**Description:**

This instruction can be used only in conjunction with the transmit state machine operating in 32x1 sparse hw-indexed mode.

The src operand is compared to floating point zero.  If it is +/-0, then a single 16-bit 0 is pushed onto the queue and the ctrl metadata bit associated with the word is set in order to communicate the drop to the transmit state machine.  Otherwise the full 32-bit word is pushed and the metadata is zero.

The ctrl metadata is not externally visible unless the output queue contents are read out for debug, or if the instruction were illegally used without the transmit state machine.

## SENCD64X1– Encode 64x1 data for hardware indexed transmit state machine

**CASM assembler syntax:  **

	\[pred\] sencd64x1 \[ddsr\] = \<src64\>

**Encoding:**** **1src0/1src1

**Immediate encoding:** floating point

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

Destination must be a 1-D or multi-D fabric vector.  The fabric vector may not set ctrl, sideband advance, or sideband reset.

The destination size is considered to be 64 bits for purposes of decoding the overlaid index/ctrl bits in the output fabric DSR when the SIMD-control bit is set to SIMD-one.

**Effect on flags: **

None

**Description:**

This instruction can be used only in conjunction with the transmit state machine operating in 64x1 sparse hw-indexed mode.

The src operand is compared to floating point zero.  If it is +/-0, then a single 16-bit 0 is pushed onto the queue and the ctrl metadata bit associated with the word is set in order to communicate the drop to the transmit state machine.  Otherwise the full 64-bit word is pushed and the metadata for all four words is zero.

The ctrl metadata is not externally visible unless the output queue contents are read out for debug, or if the instruction were illegally used without the transmit state machine.

## SENCD8X1– Encode 8x1 data for hardware indexed transmit state machine

**CASM assembler syntax:  **

	\[pred\] sencd8x1 \[ddsr\] = \<src\_8b\_pair\>

**Encoding:**** **1src0/1src1

**Immediate encoding:** floating point.  The FP8 immediate is replicated on both halves of src\_8b\_pair.

**SIMD exec****u****tion:** SIMD-4

**Encoding restrictions: **

Destination must be a 1-D or multi-D fabric vector.  The fabric vector may not set ctrl, sideband advance, or sideband reset.

The destination size is considered to be 32 bits for purposes of decoding the overlaid index/ctrl bits in the output fabric DSR when the SIMD-control bit is set to SIMD-one.

**Effect on flags: **

None

**Description:**

This instruction can be used only in conjunction with the transmit state machine operating in 8x1 **or **8x2 sparse hw-indexed mode.  Using the transmit state machine in 8x2 mode may be desired if the 8-bit index value in 8x1 mode is not sufficiently large, but will result in twice the fabric bandwidth usage.

The src operand is 16 bits but is treated as a pair of 8-bit values.  Both are compared to floating point zero.  Two independent 8x1 data groups are created as follows:

- {8’b0, src\[7:0\]} is pushed onto the output queue.  If src\[7:0\] is a floating point zero, the ctrl metadata bit is set when pushed to the output queue.
- {8’b0, src\[15:8\]} is pushed onto the output queue.  If src\[15:8\] is a floating point zero, the ctrl metadata bit is set when pushed to the output queue.

Note that though the SENCD8X1 instruction always processes in pairs, the transmit state machine operates on the resulting encoding values individually.

The ctrl metadata is not externally visible unless the output queue contents are read out for debug, or if the instruction were illegally used without the transmit state machine.

## SENCD8X2– Encode 8x2 data for hardware indexed transmit state machine

**CASM assembler syntax:  **

	\[pred\] sencd8x2 \[ddsr\] = \<src\_8b\_pair\>

**Encoding:**** **1src0/1src1

**Immediate encoding:** floating point.  The FP8 immediate is replicated on both halves of src\_8b\_pair.

**SIMD exec****u****tion:** SIMD-8

**Encoding restrictions: **

Destination must be a 1-D or multi-D fabric vector.  The fabric vector may not set ctrl, sideband advance, or sideband reset.

The destination size is considered to be 16 bits for purposes of decoding the overlaid index/ctrl bits in the output fabric DSR when the SIMD-control bit is set to SIMD-one.

**Effect on flags: **

None

**Description:**

This instruction can be used only in conjunction with the transmit state machine operating in 8x2 sparse hw-indexed mode.  

The src operand is 16 bits but is treated as a pair of 8-bit values.  Both are compared to floating point zero.  In all cases, the original 16-bit operand is pushed to the output queue unchanged.  The ctrl metadata bit which is pushed with the data will be set when both 8-bit values are +/-0.0, indicating to the transmit state machine that the data group should be discarded.

The ctrl metadata is not externally visible unless the output queue contents are read out for debug, or if the instruction were illegally used without the transmit state machine.

## SENCD8X4– Encode 8x4 data for hardware indexed transmit state machine

**CASM assembler syntax:  **

	\[pred\] sencd8x4 \[ddsr\] = \<src\_8b\_quad\>

**Encoding:**** **1src0/1src1

**Immediate encoding:** floating point.  The FP8 immediate is replicated on all 4 elements of src\_8b\_quad.

**SIMD exec****u****tion:** SIMD-4

**Encoding restrictions: **

Destination must be a 1-D or multi-D fabric vector.  The fabric vector may not set ctrl, sideband advance, or sideband reset.

The destination size is considered to be 32 bits for purposes of decoding the overlaid index/ctrl bits in the output fabric DSR when the SIMD-control bit is set to SIMD-one.

**Effect on flags: **

None

**Description:**

This instruction can be used only in conjunction with the transmit state machine operating in 8x4 sparse hw-indexed mode.  

The src operand is 32 bits but is treated as a quad of 8-bit values.  All four are compared to floating point zero.  Zeroes are removed and the resulting values are packed into one or two 16-bit words which are sent to the fabric output queues.  The first non-zero value goes in bits 7:0 of the first word, then the next in bits 15:8 of the first word, and so on.  Ctrl, sideband-advance, and side-band-reset metadata sent with each data word is used by the transmit state machine to determine how many words to send and the “valid” bits to encode in the index when sending the data.  In some cases bits 11:8 of the first data word are also used as metadata.  The following table covers each of the possible cases.

| **Data valid (non-zero) bits**** 3:0** | **Word 0 ctrl** | **Word 0 sb\_adv** | **Word 0 sb\_rst** | **Word 0 bits 11:8** | **Word 1 ctrl** | **Word 1 sb\_adv** | **Word 1 sb\_rst** |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0000 | 1 | 0 | 0 | 0000 | N/A | N/A | N/A |
| 0001 | 1 | 0 | 0 | 0001 | N/A | N/A | N/A |
| 0010 | 1 | 0 | 0 | 0010 | N/A | N/A | N/A |
| 0011 | 0 | 0 | 0 | data | N/A | N/A | N/A |
| 0100 | 1 | 0 | 0 | 0100 | N/A | N/A | N/A |
| 0101 | 0 | 0 | 1 | Data | N/A | N/A | N/A |
| 0110 | 0 | 1 | 1 | Data | N/A | N/A | N/A |
| 0111 | 1 | 1 | 1 | Data | 1 | 1 | 1 |
| 1000 | 1 | 0 | 0 | 1000 | N/A | N/A | N/A |
| 1001 | 0 | 1 | 0 | Data | N/A | N/A | N/A |
| 1010 | 1 | 0 | 1 | Data | N/A | N/A | N/A |
| 1011 | 1 | 1 | 1 | Data | 0 | 1 | 1 |
| 1100 | 1 | 1 | 0 | Data | N/A | N/A | N/A |
| 1101 | 1 | 1 | 1 | Data | 1 | 0 | 1 |
| 1110 | 1 | 1 | 1 | Data | 1 | 1 | 0 |
| 1111 | 1 | 1 | 1 | Data | 0 | 0 | 0 |

In the case of all four values 0, bits 7:0 of the one word sent will be a copy of bits 31:24 of the source operand, which may be +/- zero. In other cases where an odd number of non-zero values are sent, positive zero will be encoded in the unused space.  Note that in case of all four values zero, the data sent is a marker word which is consumed by the transmit state machine and is never externally visible unless the output queue contents are read out for debug.

The metadata is not externally visible unless the output queue contents are read out for debug, or if the instruction were illegally used without the transmit state machine.

## SELECT64 – 64-bit select

**CASM assembler syntax:  **

	select64 \<dst\> = \<src0\>, \<src1\> \[, \<psrc\>\] // \<psrc\> is p0 if not explicitly specified.

**Encoding:**** **2src

**Immediate encoding:** integer

**SIMD exec****u****tion:** SIMD-2

**Encoding restrictions: **

None

**Effect on flags: **

None

**Description:**

```text
dst = psrc ? src1 : src0
```

## SETDS0A/SETDS1A/SETDDA – Set DSR Address

**CASM assembler syntax:  **One source, One destination, no flag operands

\[pred\] setaddr \<dst\_dsr\> = imm15

\[pred\] setaddr \<dst\_dsr\> = \<gpr src1\_16\>  \*\*\* alias for st16 \*\*\*

**Encoding:**** **1srcdr

**Immediate encoding:** imm15

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

The setaddr variant is new to Schrodenberg and Heisenberg; it cannot be used on Schrodinger.

**Effect on flags: **

None

**Description:**

When the source operand type is immediate, {1’b0, imm15} is copied to the address field (bits 31:16) of the selected DSR  On Schrodenberg, the DSR’s extended address bits 1 are set to zero.

convert st16 using the memory-mapped address of the DSR’s address field.  Note that on Schrodenberg, this will not affect bits 1 of the address

The setaddr variant can be used with all non-immediate source types.  On Schrodenberg, it sets DSR address bits 1:0 to bits 1:0 of the source operand.  On Heisenberg, the DSR address bits are set to bits 1:0 of the source operand

When using imm15 as a source operand, there is no penalty for using the DSR in the next instruction.  When using any other source type, there is a  penalty if the DSR is used by the next instruction.

Hardware does **not **check for write-after-write conflicts where the first instruction is a LD\*DS instruction or a memory-mapped write to the DSR register file and the second is a SETD\*A instruction both of which write the same DSR.  In order to guarantee correct execution, there must be at least two “safe” (see section **Error! Reference source not found.**) instructions between the ldds/memory-mapped write and the SETD\*A instruction.  (This restriction does not apply for SETD\*A instructions converted to ST16 by the assembler, or to SETADDR32 instructions.)

## SLL32 – shift 32-bit integer left

**CASM assembler syntax:  **Two source, optional flag destination

\[pred\] sll32.nf \<dst32\> = \<src0\_32\>, \<src1\_16\> 

Sll32 \<dst32\> = \<src0\_32\>, \<src1\_16\>

**Encoding:**** **2src-imm5

**Immediate encoding:** integer

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

Immediate shift counts are unsigned, with range 0-31.

Immediate operands are 5 bits.  Bit 4 of the imm5 shift count comes from the lsb of the opcode field.

**Effect on flags: **

Flag is set to bit shifted out, or 0 if shift count is zero.

**Description:**

```text
{flag, dst} = src0 << src1[4:0]
// Note: See section Error! Reference source not found. for additional syntax options to control flag behavior. The default
// syntax uses “unconditional-true” for source flag, AND-mode, and p0 as dest flag.
if (flag_setting) {
	if (AND_type) {
	    pdst0 = psrc & flag
	} else {
	    pdst0 = psrc | flag
	}
	if (dual_destination) {
     if (AND type)
        pdst1 = psrc & !flag
     else
        pdst1 = psrc | !flag
   }
}
```

<br>

## SLR32 – shift 32-bit integer logical right

**CASM assembler syntax:  **Two source, optional flag destination

\[pred\] slr32.nf \<dst32\> = \<src0\_32\>, \<src1\_16\> 

slr16 \<dst32\> = \<src0\_32\>, \<src1\_16\>

**Encoding:**** **2src-imm5

**Immediate encoding:** integer

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

Immediate shift counts are unsigned, with range 0-31.

Immediate operands are 5 bits.  Bit 4 of the imm5 shift count comes from the lsb of the opcode field.

**Effect on flags: **

Lsb of result is copied to flags.

**Description:**

```text
dst = src0 >> src1[4:0] // Logical shift; msbs of dest are filled with 0.
flag = dst[0]
// Note: See section Error! Reference source not found. for additional syntax options to control flag behavior. The default
// syntax uses “unconditional-true” for source flag, AND-mode, and p0 as dest flag.
if (flag_setting) {
	if (AND_type) {
	    pdst0 = psrc & flag
	} else {
	    pdst0 = psrc | flag
	}
	if (dual_destination) {
     if (AND type)
        pdst1 = psrc & !flag
     else
        pdst1 = psrc | !flag
   }
}
```

## SMERGE16X1 – Encode sparse data and merge index for 16x1 data format

**CASM assembler syntax:  **

	\[pred\] smerge16x1 \[ddsr\] = \<src0\_16\>, \<src1\_16\>

**Encoding:**** **2src

**Immediate encoding:** Floating point when no src0/src1 swap.  Integer if src0/src1 swap.

**SIMD exec****u****tion:** SIMD-4

**Encoding restrictions: **

Destination must be a 1-D or multi-D fabric vector.  The fabric vector destination DSR operand may not set ctrl.  Sideband advance or sideband reset can be set by the destination DSR operand only when not used in conjunction with a transmit state machine. 

The destination size is considered to be 32 bits for purposes of decoding the overlaid index/ctrl bits in the output fabric DSR when the SIMD-control bit is set to SIMD-one.

**Effect on flags: **

None

**Description:**

This instruction can either be used in conjunction with the transmit state machine operating in 16x1 sparse sw-indexed mode, or can be used without a transmit state machine.  

The src1 operand is compared to floating point zero. 

When operating with a transmit state machine, and src1 is +/-0.0, only the src0 word is pushed to the output queue and the ctrl/sideband advance/sideband reset metadata bits associated with the word are set to 0 to indicate to the transmit state machine that the data group should be dropped.

When operating without a transmit state machine and src1 is +/-0.0, no words are pushed to the output queue.

In both cases, if src1 is not +/- 0.0, src1 followed by src0 are pushed to the output queue.  In the case where the instruction is used in conjunction with a transmit state machine, the first word’s metadata {ctrl, sb\_adv, sb\_rst} is set to {0, 1, 0}, which is the number of valid words in the data group (all SMERGE instructions use this convention.)  

When not used with the transmit state machine, no metadata is added, though any sideband advance/reset metadata from the DSR destination operand will be passed through unchanged.  In the special case of all data in a SIMD group dropped, and the DSR has specified addition of sideband advance or reset, a control wavelet which has all commands set to NOP, no-CE is manufactured to carry the sideband advance/reset.  The control wavelet is constructed to work whether or not the fabric is using enhanced mode.  When used with vector predication, no control wavelet will be constructed if all operations in the final instruction cycle where sideband advance/reset would normally be attached have false predicates.

 Marking of the word count using ctrl/sb\_adv/sb\_rst  is not externally visible unless the output queue contents are read out for debug.

## SMERGE16X2– Encode sparse data and merge index for 16x2 data format

**CASM assembler syntax:  **

	\[pred\] smerge16x2 \[ddsr\] = \<src0\_16\>, \<src1\_16\_pair\>

**Encoding:**** **2src

**Immediate encoding:** Floating point when no src0/src1 swap.  Integer if src0/src1 swap.

When no src0/src1 swap, a fp-16 immediate value is replicated on both halves of src1\_16\_pair.

**SIMD exec****u****tion:** SIMD-2

**Encoding restrictions: **

Destination must be a 1-D or multi-D fabric vector.  The fabric vector destination DSR operand may not set ctrl.  Sideband advance or sideband reset can be set by the destination DSR operand only when not used in conjunction with a transmit state machine.

The destination size is considered to be 16 bits for purposes of decoding the overlaid index/ctrl bits in the output fabric DSR when the SIMD-control bit is set to SIMD-one.

**Effect on flags: **

None

**Description:**

This instruction can either be used in conjunction with the transmit state machine operating in 16x2 sparse sw-indexed mode, or can be used without a transmit state machine.  

The src1 operand is 32 bits for address calculation purposes, but is treated as a pair of 16-bit fp16 values.  Both are compared to floating point zero. 

When operating with a transmit state machine, and both src1 values are +/-0.0, only the src0 word is pushed to the output queue and the ctrl/sideband advance/sideband reset metadata bits associated with the word are set to 0 to indicate to the transmit state machine that the data group should be dropped.

When operating without a transmit state machine and both src1 values are +/-0.0, no words are pushed to the output queue.

In both cases, if either or both src1 values are not +/- 0.0, then data is pushed to the output queue as follows:

- Src0 is shifted left by one bit and bit 0 is set if src1\[15:0\] is non zero, and bit 1 is set if src1\[31:16\] is non zero.  The resulting value is pushed to the queue.  Note that it is **required** that bit 0 of src0 is zero to achieve a valid 16x2 encoding.
- If src1\[15:0\] is not +/-0.0, it is pushed to the queue
- If src1\[31:16\] is not +/-0.0, it is pushed to the queue

Note that the purpose of shifting src0 left by 1 so that the full 14-bit index range of the 16x2 format can be covered by a DSR operating in address-as-operand mode

In the case where the instruction is used in conjunction with a transmit state machine, the first word’s metadata {ctrl, sb\_adv, sb\_rst} is set to encode the number of valid words in the group, either  {0, 1, 0} or {0, 1, 1} (all SMERGE instructions use this convention.)  

When not used with the transmit state machine, no metadata is added, though any sideband advance/reset metadata from the DSR destination operand will be passed through unchanged.  In the special case of all data in a SIMD group dropped, and the DSR has specified addition of sideband advance or reset, a control wavelet which has all commands set to NOP, no-CE is manufactured to carry the sideband advance/reset.  The control wavelet is constructed to work whether or not the fabric is using enhanced mode. When used with vector predication, no control wavelet will be constructed if all operations in the final instruction cycle where sideband advance/reset would normally be attached have false predicates.

 Marking of the word count using ctrl/sb\_adv/sb\_rst  is not externally visible unless the output queue contents are read out for debug.

## SMERGE16X4 – Encode sparse data and merge index for 16x4 data format

**CASM assembler syntax:  **

	\[pred\] smerge16x4 \[ddsr\] = \<src0\_16\>, \<src1\_16\_quad\>

**Encoding:**** **2src

**Immediate encoding:** Floating point when no src0/src1 swap.  Integer if src0/src1 swap.

When no src0/src1 swap, a fp-16 immediate value is replicated on all four elements of src1\_16\_quad.

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

Destination must be a 1-D or multi-D fabric vector.  The fabric vector destination DSR operand may not set ctrl.  Sideband advance or sideband reset can be set by the destination DSR operand only when not used in conjunction with a transmit state machine.

The destination size is considered to be 16 bits for purposes of decoding the overlaid index/ctrl bits in the output fabric DSR when the SIMD-control bit is set to SIMD-one.

**Effect on flags: **

None

**Description:**

This instruction can either be used in conjunction with the transmit state machine operating in 16x4 sparse sw-indexed mode, or can be used without a transmit state machine.  

The src1 operand is 64 bits for address calculation purposes, but is treated as a quad of 16-bit fp16 values.  All four are compared to floating point zero. 

When operating with a transmit state machine, and all four src1 values are +/-0.0, only the src0 word is pushed to the output queue and the ctrl/sideband advance/sideband reset metadata bits associated with the word are set to 0 to indicate to the transmit state machine that the data group should be dropped.

When operating without a transmit state machine and all four src1 values are +/-0.0, no words are pushed to the output queue.

In both cases, if any combination of src1 values are not +/- 0.0, then data is pushed to the output queue as follows:

- Src0 is shifted left by one bit and then bit 0 is set if src1\[15:0\] is non zero,  bit 1 is set 1 if src1\[31:16\] is non zero, bit 2 is set if src1\[47;32\] is non-zero, and bit 3 is set if src1\[63:48\] is non-zero.  The resulting value is pushed to the queue.   Note that it is **required** that bits 2:0 of src0 are zero to achieve a valid 16x4 encoding.
- If src1\[15:0\] is not +/-0.0, it is pushed to the queue
- If src1\[31:16\] is not +/-0.0, it is pushed to the queue
- If src1\[47:32\] is not +/-0.0, it is pushed to the queue
- If src1\[63:48\] is not +/-0.0, it is pushed to the queue

Note that the purpose of shifting src0 left by 1 so that the full 12-bit index range of the 16x2 format can be covered by a DSR operating in address-as-operand mode

In the case where the instruction is used in conjunction with a transmit state machine, the first word’s metadata {ctrl, sb\_adv, sb\_rst} is set to encode the number of valid words in the group, either  {0, 1, 0} or {0, 1, 1} (all SMERGE instructions use this convention.)  

When not used with the transmit state machine, no metadata is added, though any sideband advance/reset metadata from the DSR destination operand will be passed through unchanged.  In the special case of all data in a SIMD group dropped, and the DSR has specified addition of sideband advance or reset, a control wavelet which has all commands set to NOP, no-CE is manufactured to carry the sideband advance/reset.  The control wavelet is constructed to work whether or not the fabric is using enhanced mode. When used with vector predication, no control wavelet will be constructed if all operations in the final instruction cycle where sideband advance/reset would normally be attached have false predicates.

 Marking of the word count using ctrl/sb\_adv/sb\_rst  is not externally visible unless the output queue contents are read out for debug.

## SMERGE32X1 – Encode sparse data and merge index for 32x1 data format

**CASM assembler syntax:  **

	\[pred\] smerge32x1 \[ddsr\] = \<src0\_16\>, \<src1\_32\>

**Encoding:**** **2src

**Immediate encoding:** Floating point when no src0/src1 swap.  Integer if src0/src1 swap.

**SIMD exec****u****tion:** SIMD-2

**Encoding restrictions: **

Destination must be a 1-D or multi-D fabric vector.  The fabric vector destination DSR operand may not set ctrl.  Sideband advance or sideband reset can be set by the destination DSR operand only when not used in conjunction with a transmit state machine.

The destination size is considered to be 16 bits for purposes of decoding the overlaid index/ctrl bits in the output fabric DSR when the SIMD-control bit is set to SIMD-one.

**Effect on flags: **

None

**Description:**

This instruction can either be used in conjunction with the transmit state machine operating in 32x1 sparse sw-indexed mode, or can be used without a transmit state machine.  

See DMERGE32X1 for an equivalent instruction which does not discard zeros.

The src1 operand is compared to floating point zero. 

When operating with a transmit state machine, and src1 is +/-0.0, only the src0 word is pushed to the output queue and the ctrl/sideband advance/sideband reset metadata bits associated with the word are set to 0 to indicate to the transmit state machine that the data group should be dropped.

When operating without a transmit state machine and src1 is +/-0.0, no words are pushed to the output queue.

In both cases, if src1 is not +/- 0.0, src0 followed by src1 are pushed to the output queue.  In the case where the instruction is used in conjunction with a transmit state machine, the first word’s metadata {ctrl, sb\_adv, sb\_rst} is set to {0, 1, 1}, which is the number of valid words in the data group (all SMERGE instructions use this convention.)  

When not used with the transmit state machine, no metadata is added, though any sideband advance/reset metadata from the DSR destination operand will be passed through unchanged.  In the special case of all data in a SIMD group dropped, and the DSR has specified addition of sideband advance or reset, a control wavelet which has all commands set to NOP, no-CE is manufactured to carry the sideband advance/reset.  The control wavelet is constructed to work whether or not the fabric is using enhanced mode. When used with vector predication, no control wavelet will be constructed if all operations in the final instruction cycle where sideband advance/reset would normally be attached have false predicates.

 Marking of the word count using ctrl/sb\_adv/sb\_rst  is not externally visible unless the output queue contents are read out for debug.

## SMERGE64X1 – Encode sparse data and merge index for 64x1 data format

**CASM assembler syntax:  **

	\[pred\] smerge64x1 \[ddsr\] = \<src0\_16\>, \<src1\_64\>

**Encoding:**** **2src

**Immediate encoding:** Floating point when no src0/src1 swap.  Integer if src0/src1 swap.

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

Destination must be a 1-D or multi-D fabric vector.  The fabric vector destination DSR operand may not set ctrl.  Sideband advance or sideband reset can be set by the destination DSR operand only when not used in conjunction with a transmit state machine.

The destination size is considered to be 16 bits for purposes of decoding the overlaid index/ctrl bits in the output fabric DSR when the SIMD-control bit is set to SIMD-one.

**Effect on flags: **

None

**Description:**

This instruction can either be used in conjunction with the transmit state machine operating in 64x1 sparse sw-indexed mode, or can be used without a transmit state machine.  

See DMERGE64X1 for an equivalent instruction which does not discard zeros.

The src1 operand is compared to floating point zero. 

When operating with a transmit state machine, and src1 is +/-0.0, only the src0 word is pushed to the output queue and the ctrl/sideband advance/sideband reset metadata bits associated with the word are set to 0 to indicate to the transmit state machine that the data group should be dropped.

When operating without a transmit state machine and src1 is +/-0.0, no words are pushed to the output queue.

In both cases, if src1 is not +/- 0.0, src0 followed by src1 are pushed to the output queue.  In the case where the instruction is used in conjunction with a transmit state machine, the first word’s metadata {ctrl, sb\_adv, sb\_rst} is set to {1, 0, 1}, which is the number of valid words in the data group (all SMERGE instructions use this convention.)  

When not used with the transmit state machine, no metadata is added, though any sideband advance/reset metadata from the DSR destination operand will be passed through unchanged.  In the special case of all data in a SIMD group dropped, and the DSR has specified addition of sideband advance or reset, a control wavelet which has all commands set to NOP, no-CE is manufactured to carry the sideband advance/reset.  The control wavelet is constructed to work whether or not the fabric is using enhanced mode. When used with vector predication, no control wavelet will be constructed if all operations in the final instruction cycle where sideband advance/reset would normally be attached have false predicates.

 Marking of the word count using ctrl/sb\_adv/sb\_rst  is not externally visible unless the output queue contents are read out for debug.

## SMERGE8X1 – Encode sparse data and merge index for 8x1 data format

**CASM assembler syntax:  **

	\[pred\] smerge8x1 \[ddsr\] = \<src0\_8b\_pair\>, \<src1\_8b\_pair\>

**Encoding:**** **2src

**Immediate encoding:** Floating point when no src0/src1 swap.  Integer if src0/src1 swap.

Note that when src0 is an immediate, the immediate is treated as a 16-bit immediate, so the upper 8 bits will either be all-0 or all-1 depending on sign extension.

When no src0/src1 swap, an fp-8 immediate value is replicated on both halves of src1\_8b\_pair.

FP8e5 format is always used when decoding the 4-bit immediate to an FP8 immediate.  This means that if the data is intended to be used in an FP8E4 context, the immediate value encoded will be incorrect except for +/-0.0 and +/-2.0 unless adjustments are made at assembly time.  See section 4.1 for more details.

**SIMD exec****u****tion:** SIMD-4

**Encoding restrictions: **

Destination must be a 1-D or multi-D fabric vector.  The fabric vector destination DSR operand may not set ctrl.  Sideband advance or sideband reset can be set by the destination DSR operand only when not used in conjunction with a transmit state machine.

The destination size is considered to be 32 bits for purposes of decoding the overlaid index/ctrl bits in the output fabric DSR when the SIMD-control bit is set to SIMD-one.

**Effect on flags: **

None

**Description:**

This instruction can either be used in conjunction with the transmit state machine operating in 8x1 sparse sw-indexed mode, or can be used without a transmit state machine.  

Src1 is 16 bits but is treated as two fp8 floating point values. Both are compared to floating point 0.0.   The src0 operand is treated as two independent 8-bit integer values.

When operating without a transmit state machine, and src1\[7:0\] is +/-0.0, no data word is pushed to the output queue for the first value.

When operating with a transmit state machine, regardless of the value of src1\[7:0\], **or **if operating without a transmit state machine and src1\[7:0\] is not +/-0.0, {src0\[7:0\], src1\[7:0\]} is pushed onto the output queue. 

When operating with a transmit state machine, the ctrl/sideband advance/sideband reset metadata bits associated with the word are set to {0, 0, 1} when src1\[7:0\] is non-zero, or {0,0,0} when src1\[7:0\] is +/-0.0. (Like all SMERGE instructions, this encodes the number of valid words that are part of the data group).

When operating without a transmit state machine, the metadata is always zero.

The same process is then repeated using src1\[15:8\] and src0\[15:8\].

When not used with the transmit state machine, no metadata is added, though any sideband advance/reset metadata from the DSR destination operand will be passed through unchanged.  In the special case of all data in a SIMD group dropped, and the DSR has specified addition of sideband advance or reset, a control wavelet which has all commands set to NOP, no-CE is manufactured to carry the sideband advance/reset.  The control wavelet is constructed to work whether or not the fabric is using enhanced mode. When used with vector predication, no control wavelet will be constructed if all operations in the final instruction cycle where sideband advance/reset would normally be attached have false predicates.

Note that because the two halves of src0 are independent, it may be difficult to use a DSR in address-as-operand mode with this instruction.  Address-as-operand mode provides only a 15-bit value, so bit 15 of src0 could  never be set in this case.  Also, addresses are calculated as 15-bit quantities, so there may be undesirable carries from the lower 8 bits to the upper 8 bits.

Marking of the word count using ctrl/sb\_adv/sb\_rst  is not externally visible unless the output queue contents are read out for debug.

## SMERGE8X2 – Encode sparse data and merge index for 8x2 data format

**CASM assembler syntax:  **

	\[pred\] smerge8x2 \[ddsr\] = \<src0\_16\>, \<src1\_8b\_pair\>

**Encoding:**** **2src

**Immediate encoding:** Floating point when no src0/src1 swap.  Integer if src0/src1 swap.

When no src0/src1 swap, an fp-8 immediate value is replicated on both halves of src1\_8b\_pair.

FP8E5 format is always used when decoding the 4-bit immediate to an FP8 immediate.  This means that if the data is intended to be used in an FP8E4 context, the immediate value encoded will be incorrect except for +/-0.0 and +/-2.0 unless adjustments are made at assembly time.  See section 4.1 for more details.

**SIMD exec****u****tion:** SIMD-4

**Encoding restrictions: **

Destination must be a 1-D or multi-D fabric vector.  The fabric vector destination DSR operand may not set ctrl.  Sideband advance or sideband reset can be set by the destination DSR operand only when not used in conjunction with a transmit state machine.

The destination size is considered to be 32 bits for purposes of decoding the overlaid index/ctrl bits in the output fabric DSR when the SIMD-control bit is set to SIMD-one.

**Effect on flags: **

None

**Description:**

This instruction can either be used in conjunction with the transmit state machine operating in 8x2 sparse sw-indexed mode, or can be used without a transmit state machine.  

Src1 is 16 bits but is treated as two fp8 floating point values. Both are compared to floating point 0.0.

When operating without a transmit state machine, and both src1\[7:0\] and src1\[15:8\] are +/-0.0, no data is pushed to the output queue

When operating with a transmit state machine, and both halves of src1 are +/-0.0, only src0 is pushed to the output queue.

In either case, if either or both halves of src1 is not +/-0.0, src0 followed by src1 is pushed to the output queue.

When operating with a transmit state machine, the ctrl/sideband advance/sideband reset metadata bits associated with the word are set to {0, 1, 0} when src1\[7:0\] is non-zero, or {0, 0, 0} when src1\[7:0\] is +/-0.0.  (Like all SMERGE instructions, this encodes the number of valid words that are part of the data group).

When not used with the transmit state machine, no metadata is added, though any sideband advance/reset metadata from the DSR destination operand will be passed through unchanged.  In the special case of all data in a SIMD group dropped, and the DSR has specified addition of sideband advance or reset, a control wavelet which has all commands set to NOP, no-CE is manufactured to carry the sideband advance/reset.  The control wavelet is constructed to work whether or not the fabric is using enhanced mode. When used with vector predication, no control wavelet will be constructed if all operations in the final instruction cycle where sideband advance/reset would normally be attached have false predicates.

Marking of the word count using ctrl/sb\_adv/sb\_rst  is not externally visible unless the output queue contents are read out for debug.

## SMERGE8X4 – Encode sparse data and merge index for 8x4 data format

**CASM assembler syntax:  **

	\[pred\] smerge8x4 \[ddsr\] = \<src0\_16\>, \<src1\_8b\_quad\>

**Encoding:**** **2src

**Immediate encoding:** Floating point when no src0/src1 swap.  Integer if src0/src1 swap.

When no src0/src1 swap, an fp-8 immediate value is replicated on all four elements of src1\_8b\_quad.

FP8E5 format is always used when decoding the 4-bit immediate to an FP8 immediate.  This means that if the data is intended to be used in an FP8E4 context, the immediate value encoded will be incorrect except for +/-0.0 and +/-2.0 unless adjustments are made at assembly time.  See section 4.1 for more details.

**SIMD exec****u****tion:** SIMD-2

**Encoding restrictions: **

Destination must be a 1-D or multi-D fabric vector.  The fabric vector destination DSR operand may not set ctrl.  Sideband advance or sideband reset can be set by the destination DSR operand only when not used in conjunction with a transmit state machine.

The destination size is considered to be 16 bits for purposes of decoding the overlaid index/ctrl bits in the output fabric DSR when the SIMD-control bit is set to SIMD-one.

**Effect on flags: **

None

**Description:**

This instruction can either be used in conjunction with the transmit state machine operating in 8x4 sparse sw-indexed mode, or can be used without a transmit state machine.  

Src1 is 32 bits but is treated as four fp8 floating point values. All four are compared to floating point 0.0.

When operating without a transmit state machine, and all four src1 slices are +/-0.0, no data is pushed to the output queue

When operating with a transmit state machine, and all four src1 slices are +/-0.0, only src0 is pushed to the output queue.

In either case, if any of the src1 slices are non zero, the first word pushed to the queue is constructed as follows:

- Initial value is src0 \<\< 1
- Bit 0 is set if src1\[7:0\] is non-zero
- Bit 1 is set if src1\[15:8\] is non-zero
- Bit 2 is set if src1\[23:16\] is non-zero
- Bit 3 is set if src1\[31:24\] is non-zero

Note that the purpose of shifting src0 left by 1 so that the full 12-bit index range of the 8x4 format can be covered by a DSR operating in address-as-operand mode.  However, it is **required** that src0\[2:0\] is always zero or the 8x4 encoding will be incorrect.

Following the first word, the four 8-bit values are packet according to 8x4 packing rules and pushed to the output queue.  The first non-zero value (starting at the lsbs of src1) goes in bits 7:0 of the first word pushed; the second in bits 15:8 of the first word, and so on.

When operating with a transmit state machine, the ctrl/sideband advance/sideband reset metadata bits associated with the word are set to the length of the encoded data group.  This will be {0, 0, 0} for all four bytes +/-0.0.  It will be {0, 1, 0} for one or two words non-zero, and will be {0, 1, 1} for three or four bytes non-zero. (Like all SMERGE instructions, this encodes the number of valid 16-bit words that are part of the data group).

When not used with the transmit state machine, no metadata is added, though any sideband advance/reset metadata from the DSR destination operand will be passed through unchanged.  In the special case of all data in a SIMD group dropped, and the DSR has specified addition of sideband advance or reset, a control wavelet which has all commands set to NOP, no-CE is manufactured to carry the sideband advance/reset.  The control wavelet is constructed to work whether or not the fabric is using enhanced mode. When used with vector predication, no control wavelet will be constructed if all operations in the final instruction cycle where sideband advance/reset would normally be attached have false predicates.

Marking of the word count using ctrl/sb\_adv/sb\_rst  is not externally visible unless the output queue contents are read out for debug.

## ST16 – Store 16-bit GPR to memory

**CASM assembler syntax:  **One source, One destination, no flag operands

\[pred\] st16 \<dst16\> = \<src1\_gpr16\>

\[pred\] mov16 \<dst16\> = \<src1\_gpr16\>  // may be deprecated for store ops

**Encoding:**** **1srcsr

**Immediate encoding:** 15-bit address

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

None

**Effect on flags: **

None

**Architecture specific behavior changes:**

**Description:**

Though other destination types are allowed, the primary purpose of this instruction is to store a 16-bit GPR to memory using the imm15 address encoded in the instruction.

The imm15 operand of this instruction is an address not data.  MOVRI16 can be used to copy a 16-bit immediate to a register.

<br>

## ST64 – Store 64-bit GPR to memory

**CASM assembler syntax:  **One source, One destination, no flag operands

\[pred\] st64 \<dst64\> = \<src1\_gpr64\>

\[pred\] mov64 \<dst64\> = \<src1\_gpr64\> // may be deprecated for store ops

**Encoding:**** **1srcsr

**Immediate encoding:** 32-bit aligned address

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

None

**Effect on flags: **

None

**Architecture specific behavior changes:**

On Schrodenberg, when using an immediate address, the entire address space cannot be accessed; only the lower 64KB.

**Description:**

Though other destination types are allowed, the primary purpose of this instruction is to store a 64-bit GPR to memory using the imm14 address encoded in the instruction.

<table>
  <thead>
    <tr>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="3"></td>
      <td colspan="3"></td>
      <td colspan="2"></td>
      <td></td>
      <td colspan="5"></td>
      <td colspan="4"></td>
      <td colspan="12"></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="3"></td>
      <td colspan="3"></td>
      <td colspan="2"></td>
      <td></td>
      <td colspan="5"></td>
      <td colspan="4"></td>
      <td colspan="12"></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td colspan="15"></td>
      <td colspan="4"></td>
      <td colspan="12"></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td colspan="15"></td>
      <td colspan="4"></td>
      <td colspan="12"></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td colspan="15"></td>
      <td colspan="4"></td>
      <td colspan="12"></td>
    </tr>
  </tbody>
</table>

<table>
  <thead>
    <tr>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="3"></td>
      <td colspan="3"></td>
      <td colspan="2"></td>
      <td></td>
      <td colspan="5"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="12"></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="3"></td>
      <td colspan="3"></td>
      <td colspan="2"></td>
      <td></td>
      <td colspan="5"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="12"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="16"></td>
      <td></td>
      <td colspan="2"></td>
      <td></td>
      <td colspan="12"></td>
    </tr>
  </tbody>
</table>

## STDDSA – Store destination DSR address

**CASM assembler syntax** source, One destination, no flag operands

\[pred\] stdsa \<dst32\> = \<ddsr\>

Note that the common mnemonic stdsa is used for all of STDDSA, STS0DSA, and STS1DSA.  The instructions are distinguished at the assembly level by the DSR type being stored.

**Encoding:**** **1srcsr

**Immediate encoding:** 32-bit aligned address

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

None.

**Effect on flags: **

None

**Architecture specific behavior changes:**

On Schrodenberg, when using an immediate destination address, the entire address space cannot be accessed; only the lower 64KB.

**Description:**

The Address portions of Destination the DSR specified by \<ddsr\> is stored to the 32-bit destination.

On Heisenberg 

{1’b0, fifo\_wrap, addr\[1:0\]}

On Schrodenberg, :

	{12’b0, fifo\_wrap, addr\[1:0\]}

When \[ddsr\] is used as the destination operand, the DSR may not be microthreaded.

## STDWDS – Store destination DSR in 64-bit format

**CASM assembler syntax:  **One source, One destination, no flag operands

\[pred\] stdwds \<dst64\> = \<ddsr\> // May be deprecated

\[pred\] mov64 \<dst64\> = \<ddsr\>

**Encoding:**** **1srcsr

**Immediate encoding:** 32-bit aligned address

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

Destination may not be \[ddsr\].  

On Schrodinger, if the destination is GPR, it must be R0, R4, R8, or R12.  Heisenberg may use any 64-bit GPR.

**Effect on flags: **

None

**Architecture specific behavior changes:**

On Schrodenberg, when using an immediate address, the entire address space cannot be accessed; only the lower 64KB.

**Description:**

The Destination DSR specified by \<ddsr\> is stored to memory or GPRs in 64-bit format.

On Schrodinger, if the destination is a GPR, the 64-bit value is split across four contiguous 16-bit registers.  On Heisenberg, a single 64-bit register destination is used.

<table>
  <thead>
    <tr>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="3"></td>
      <td colspan="3"></td>
      <td colspan="2"></td>
      <td></td>
      <td colspan="5"></td>
      <td colspan="4"></td>
      <td colspan="12"></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="3"></td>
      <td colspan="3"></td>
      <td colspan="2"></td>
      <td></td>
      <td colspan="5"></td>
      <td colspan="4"></td>
      <td colspan="12"></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td colspan="15"></td>
      <td colspan="4"></td>
      <td colspan="12"></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td colspan="15"></td>
      <td colspan="4"></td>
      <td colspan="12"></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td colspan="15"></td>
      <td colspan="4"></td>
      <td colspan="12"></td>
    </tr>
  </tbody>
</table>

<table>
  <thead>
    <tr>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="3"></td>
      <td colspan="3"></td>
      <td colspan="2"></td>
      <td></td>
      <td colspan="5"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="12"></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="3"></td>
      <td colspan="3"></td>
      <td colspan="2"></td>
      <td></td>
      <td colspan="5"></td>
      <td></td>
      <td></td>
      <td></td>
      <td></td>
      <td colspan="12"></td>
    </tr>
    <tr>
      <td></td>
      <td colspan="16"></td>
      <td></td>
      <td colspan="2"></td>
      <td></td>
      <td colspan="12"></td>
    </tr>
  </tbody>
</table>

## STS0DSA/STS1DSA – Store destination DSR address

**CASM assembler syntax:  **One source, One destination, no flag operands

\[pred\] stdsa \<dst32\> = \<s0dsr\>

\[pred\] stdsa \<dst32\> = \<s1dsr\>

Note that the common mnemonic stdsa is used for all of STDDSA, STS0DSA, and STS1DSA.  The instructions are distinguished at the assembly level by the DSR type being stored.

**Encoding:**** **1srcsr

**Immediate encoding:** 32-bit aligned address

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

None

**Effect on flags: **

None

**Architecture specific behavior changes:**

On Schrodenberg, when using an immediate destination address, the entire address space cannot be accessed; only the lower 64KB.

**Description:**

## STS0WDS/STS1WDS – Store source DSR in 64-bit format.

**CASM assembler syntax:  **One source, One destination, no flag operands

\[pred\] sts0wds \<dst64\> = \<s0dsr\>

\[pred\] mov64 \<dst64\> = \<s0dsr\> // may be deprecated

\[pred\] sts1wds \<dst64\> = \<s1dsr\> 

\[pred\] mov64 \<dst64\> = \<s1dsr\> // may be deprecated

**Encoding:**** **1srcsr

**Immediate encoding:** 32-bit aligned address

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions:**** **

On Schrodinger, if the destination is GPR, it must be R0, R4, R8, or R12.  Heisenberg may use any 64-bit GPR.

**Effect on flags: **

None

**Architecture specific behavior changes:**

On Schrodenberg, when using an immediate address, the entire address space cannot be accessed; only the lower 64KB.

**Description:**

The source DSR specified by s0dsr or s1dsr is read and stored to memory or GPRs in 64-bit format.

When used with a 14-bit immediate destination address operand, it is scaled by a factor of two.  In other words, the lsb of the 15 bit address is implicitly 0 and all 15 bits of address space are addressable.  

When used with a register indirect address, the address must be 64-bit aligned. 

When \[ddsr\] is used as the destination operand, the DSR may not be microthreaded.  If the DSR references memory, it uses a 64-bit operand size.

On Schrodinger, if the destination is a GPR, the 64-bit value is split across four contiguous 16-bit registers.  On Heisenberg, a single 64-bit register destination is used.

## STXDS – Store XDSR

**CASM assembler syntax:  **One source, One destination, no flag operands

\[pred\] stxds \<dst64\> = \<src1\_xdsr\> 

\[pred\] mov64 \<dst64\> = \<src1\_xdsr\> // may be deprecated

**Encoding:**** **1srcsr

**Immediate encoding:** 32-bit aligned address

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

On Schrodinger, if the destination is GPR, it must be R0, R4, R8, or R12.  Heisenberg may use any 64-bit GPR.

**Effect on flags: **

None

**Architecture specific behavior changes:**

On Schrodenberg, when using an immediate address, the entire address space cannot be accessed; only the lower 64KB.

**Description:**

Copies 64-bit XDSR to destination.

When used with a 14-bit immediate destination address operand, it is scaled by a factor of two.  In other words, the lsb of the 15 bit address is implicitly 0 and all 15 bits of address space are addressable.  

When used with a register indirect address, the address must be 64-bit aligned. 

On Schrodinger, if the destination is a GPR, the 64-bit value is split across four contiguous 16-bit registers.  On Heisenberg, a single 64-bit register destination is used.

## SUB16/SUB32/SUB64 – 16/32/64-bit integer subtract

**CASM assembler syntax:**  Two source, optional flag destination

\[pred\] sub16.nf \<dst16\> = \<src0\_16\>, \<src1\_16\>

sub16\[.f|.z|.n\] \<dst16\> = \<src0\_16\>, \<src1\_16\>

\[pred\] sub32\[.nf\] \<dst32\> = \<src0\_32\>, \<src1\_32\>

sub32\[.f|.z|.n\] \<dst32\> = \<src0\_32\>, \<src1\_32\>

\[pred\] sub64\[.nf\] \<dst64\> = \<src0\_64\>, \<src1\_64\>

sub64\[.f|.z|.n\] \<dst64\> = \<src0\_64\>, \<src1\_64\>

**Encoding:** 2src, 2src-imm12 (except for .z and .n flag-setting variants)

**Immediate encoding:**** **Integer

**SIMD exec****u****tion:** SIMD-8 (SUB16); SIMD-4 (SUB32); SIMD-2 (SUB64)

**Encoding restrictions:** None

**Effect on flags:** flag can be set to Carry out (.f variant), when result is zero (.z variant), or when result is negative (.n variant)

**Description:**

```text
{carry, dst} = src0 + ~src1 + 1
// Note: See section Error! Reference source not found. for additional syntax options to control flag behavior. The default
// syntax uses “unconditional-true” for source flag, AND-mode, and p0 as dest flag.
if (flag_setting) {
	if (.Z variant)
      flag = (dst == 0)
   else if (.N variant)
      flag = dst[msb] == 1
   else
      flag = carry
  
	if (AND_type) {
	    pdst0 = psrc & flag
	} else {
	    pdst0 = psrc | flag
	}
	if (dual_destination) {
     if (AND type)
        pdst1 = psrc & !flag
     else
        pdst1 = psrc | !flag
   }
}

```

Both sources and the destination are 64-bit integers.

The carry flag is defined as the carry out of (src0 + ~src1 + 1) where ~src1 is an operand-sized quantity.  Another way to look at it is that it is set to 1 if (src0 \>= src1) when both src0 and src1 are interpreted as unsigned integers.<br>

## SUBC64 – 64-bit integer subtract with carry

**CASM assembler syntax:**  Two source, flag source, optional flag destination

subc64\[.nf\] \<dst64\> = \<src0\_64\>, \<src1\_64\>

**Encoding:** 2src

**Immediate encoding:**** **Integer

**SIMD exec****u****tion:** SIMD-2

**Encoding restrictions:**** **None

**Effect on flags:** flag is set to carry-out.

**Description:**

```text
{flag, dst} = src0 + ~src1 + cflag
// Note: See section Error! Reference source not found. for additional syntax options to control flag behavior. The default
// syntax uses p0 for source flag, and p0 as dest flag.
if (flag_setting) {
	pdst0 = flag
	if (dual_destination) {
     pdst1 = !flag
   }
}


```

Both sources and the destination are 64-bit integers.

The flag output is defined as the carry out of (src0 + ~src1 + cflag) where ~src1 is a 64-bit quantity.

## SXTD1664 – Sign extend 16-bit integer to 64-bits.

**CASM assembler syntax:  **One source, One destination, no flag operands

\[pred\] sxtd1664 \<dst64\> = \<src\_16\>

**Encoding:**** **1src0/1src1

**Immediate encoding:** integer

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

None

**Effect on flags: **

None

**Description:**

```text
dst[63:0] = sign_extend(src[15:0])
```

Note that the sxtd16 instruction can be used for sign extending to only 32 bits.

## SXTD32 – Sign extend 32-bit integer to 64-bits.

**CASM assembler syntax:  **One source, One destination, no flag operands

\[pred\] sxtd32 \<dst64\> = \<src\_32\>

**Encoding:**** **1src0/1src1

**Immediate encoding:** integer

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

None

**Effect on flags: **

None

**Description:**

```text
dst[63:0] = sign_extend(src[31:0])
```

## TPZ16 – 16 bit transpose

**CASM assembler syntax:****  **One Source, One Dest

\[pred\] tpz16 \<dst16\> = \<src16\>

**Encoding:** 1src0/1src1

**Immediate encoding:**** **N/A

**SIMD exec****u****tion:** SIMD-8 (16-bit)

**Encoding restrictions:**

Destination must be of type \[ddsr\]; Source must be of type \[sdsr\].  Vector predication is not allowed. See below for additional restrictions on the types of DSRs supported. 

**Effect on flags:** None

**Description:**

The TPZ16 instruction performs a transpose of a matrix with 16-bit operand size.  The matrix may be of arbitrary size, except that it must be a multiple of 2 words in size.  The source and destination matrix must use non-overlapping memory and must start on 32-bit aligned addresses.  Row stride must be a multiple of 2 words.  The instruction’s memory access pattern is optimized for matrices which are a multiple of 16 words and columns with multiple-of-16-word row/column stride, though it will work well with most other matrix sizes and alignments.

For purposes of this description, both the source and destination matrix are stored in row-major order.  With the “upper-left” corner at coordinates \[0\]\[0\] having the minimum address and coordinate \[num\_rows-1\]\[num\_cols-1\] having the maximum address.  The delta between the address of element \[1\]\[0\] and element \[0\]\[0\] is the row stride.  Padding is allowed at the end of the rows, so row stride is not necessarily equal to the number of columns.

Both the source and destination must be either 1-D or multi-D memory DSRs, and both must be of the same type.  In the case of multi-D DSRs, the lengths of all dimensions must be the same. The DSRs have unique encoded attributes for the transpose instructions which are slightly different from other instructions.

The DSR operands must be in normal mode.  Single step, microthread, and vector step mode are not allowed.  Bit 51 of the DSR is the row-first bit (described below), bits 50:48 of the DSR is the clip count (also defined below).  The length field of the DSR providing vector length must be as defined below.

The instruction works on 16x16 blocks of memory using an access pattern designed to minimize memory bank conflicts.  The instruction operates SIMD-8, reading and writing 8 words every cycle.  The transpose instructions are unique in that they pass data back and forth between different instruction cycles.  In order to make this work under all conditions, the hardware prevents interruption by microthreads except on boundaries where there is a clean break between sub-operations.

If 1-D DSRs are used, the instruction is limited to a maximum of 16 rows or 16 columns but may have an arbitrary size in the other dimension.  If multi-D DSRs are used, both row and column size are unconstrained.

The access pattern is optimized around a 16x16 matrix using a 32-cycle sequence; each cycle of the sequence is a “beat”.  The access pattern is represented in  and . The different color-coded and number blocks represent an access cycle; for example, all of the 0a/0b words in dark red are accessed in a single cycle.  Note that in the upper left and lower right quadrants, the source and destination address offset from the origin are the same, but in the other two quadrants, a transposition is required, and the offsets are different.

**Table 13 -- 16x16 Matrix layout**
<table>
  <thead>
    <tr>
      <th></th>
      <th>0</th>
      <th>1</th>
      <th>2</th>
      <th>3</th>
      <th>4</th>
      <th>5</th>
      <th>6</th>
      <th>7</th>
      <th>8</th>
      <th>9</th>
      <th>10</th>
      <th>11</th>
      <th>12</th>
      <th>13</th>
      <th>14</th>
      <th>15</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>0</td>
      <td>0a</td>
      <td>0b</td>
      <td>4a</td>
      <td>4b</td>
      <td>8a</td>
      <td>8b</td>
      <td>12a</td>
      <td>12b</td>
      <td>2a</td>
      <td>2b</td>
      <td>6a</td>
      <td>6b</td>
      <td>10a</td>
      <td>10b</td>
      <td>14a</td>
      <td>14b</td>
    </tr>
    <tr>
      <td>1</td>
      <td>0c</td>
      <td>0d</td>
      <td>4c</td>
      <td>4d</td>
      <td>8c</td>
      <td>8d</td>
      <td>12c</td>
      <td>12d</td>
      <td>2c</td>
      <td>2d</td>
      <td>6c</td>
      <td>6d</td>
      <td>10c</td>
      <td>10d</td>
      <td>14c</td>
      <td>14d</td>
    </tr>
    <tr>
      <td>2</td>
      <td>4a</td>
      <td>4b</td>
      <td>0a</td>
      <td>0b</td>
      <td>12a</td>
      <td>12b</td>
      <td>8a</td>
      <td>8b</td>
      <td>6a</td>
      <td>6b</td>
      <td>2a</td>
      <td>2b</td>
      <td>14a</td>
      <td>14b</td>
      <td>10a</td>
      <td>10b</td>
    </tr>
    <tr>
      <td>3</td>
      <td>4c</td>
      <td>4d</td>
      <td>0c</td>
      <td>0d</td>
      <td>12c</td>
      <td>12d</td>
      <td>8c</td>
      <td>8d</td>
      <td>6c</td>
      <td>6d</td>
      <td>2c</td>
      <td>2d</td>
      <td>14c</td>
      <td>14d</td>
      <td>10c</td>
      <td>10d</td>
    </tr>
    <tr>
      <td>4</td>
      <td>8a</td>
      <td>8b</td>
      <td>12a</td>
      <td>12b</td>
      <td>0a</td>
      <td>0b</td>
      <td>4a</td>
      <td>4b</td>
      <td>10a</td>
      <td>10b</td>
      <td>14a</td>
      <td>14b</td>
      <td>2a</td>
      <td>2b</td>
      <td>6a</td>
      <td>6b</td>
    </tr>
    <tr>
      <td>5</td>
      <td>8c</td>
      <td>8d</td>
      <td>12c</td>
      <td>12d</td>
      <td>0c</td>
      <td>0d</td>
      <td>4c</td>
      <td>4d</td>
      <td>10c</td>
      <td>10d</td>
      <td>14c</td>
      <td>14d</td>
      <td>2c</td>
      <td>2d</td>
      <td>6c</td>
      <td>6d</td>
    </tr>
    <tr>
      <td>6</td>
      <td>12a</td>
      <td>12b</td>
      <td>8a</td>
      <td>8b</td>
      <td>4a</td>
      <td>4b</td>
      <td>0a</td>
      <td>0b</td>
      <td>14a</td>
      <td>14b</td>
      <td>10a</td>
      <td>10b</td>
      <td>6a</td>
      <td>6b</td>
      <td>2a</td>
      <td>2b</td>
    </tr>
    <tr>
      <td>7</td>
      <td>12c</td>
      <td>12d</td>
      <td>8c</td>
      <td>8d</td>
      <td>4c</td>
      <td>4d</td>
      <td>0c</td>
      <td>0d</td>
      <td>14c</td>
      <td>14d</td>
      <td>10c</td>
      <td>10d</td>
      <td>6c</td>
      <td>6d</td>
      <td>2c</td>
      <td>2d</td>
    </tr>
    <tr>
      <td>8</td>
      <td>3a</td>
      <td>3b</td>
      <td>7a</td>
      <td>7b</td>
      <td>11a</td>
      <td>11b</td>
      <td>15a</td>
      <td>15b</td>
      <td>1a</td>
      <td>1b</td>
      <td>5a</td>
      <td>5b</td>
      <td>9a</td>
      <td>9b</td>
      <td>13a</td>
      <td>13b</td>
    </tr>
    <tr>
      <td>9</td>
      <td>3c</td>
      <td>3d</td>
      <td>7c</td>
      <td>7d</td>
      <td>11c</td>
      <td>11d</td>
      <td>15c</td>
      <td>15d</td>
      <td>1c</td>
      <td>1d</td>
      <td>5c</td>
      <td>5d</td>
      <td>9c</td>
      <td>9d</td>
      <td>13c</td>
      <td>13d</td>
    </tr>
    <tr>
      <td>10</td>
      <td>7a</td>
      <td>7b</td>
      <td>3a</td>
      <td>3b</td>
      <td>15a</td>
      <td>15b</td>
      <td>11a</td>
      <td>11b</td>
      <td>5a</td>
      <td>5b</td>
      <td>1a</td>
      <td>1b</td>
      <td>13a</td>
      <td>13b</td>
      <td>9a</td>
      <td>9b</td>
    </tr>
    <tr>
      <td>11</td>
      <td>7c</td>
      <td>7d</td>
      <td>3c</td>
      <td>3d</td>
      <td>15c</td>
      <td>15d</td>
      <td>11c</td>
      <td>11d</td>
      <td>5c</td>
      <td>5d</td>
      <td>1c</td>
      <td>1d</td>
      <td>13c</td>
      <td>13d</td>
      <td>9c</td>
      <td>9d</td>
    </tr>
    <tr>
      <td>12</td>
      <td>11a</td>
      <td>11b</td>
      <td>15a</td>
      <td>15b</td>
      <td>3a</td>
      <td>3b</td>
      <td>7a</td>
      <td>7b</td>
      <td>9a</td>
      <td>9b</td>
      <td>13a</td>
      <td>13b</td>
      <td>1a</td>
      <td>1b</td>
      <td>5a</td>
      <td>5b</td>
    </tr>
    <tr>
      <td>13</td>
      <td>11c</td>
      <td>11d</td>
      <td>15c</td>
      <td>15d</td>
      <td>3c</td>
      <td>3d</td>
      <td>7c</td>
      <td>7d</td>
      <td>9c</td>
      <td>9d</td>
      <td>13c</td>
      <td>13d</td>
      <td>1c</td>
      <td>1d</td>
      <td>5c</td>
      <td>5d</td>
    </tr>
    <tr>
      <td>14</td>
      <td>15a</td>
      <td>15b</td>
      <td>11a</td>
      <td>11b</td>
      <td>7a</td>
      <td>7b</td>
      <td>3a</td>
      <td>3b</td>
      <td>13a</td>
      <td>13b</td>
      <td>9a</td>
      <td>9b</td>
      <td>5a</td>
      <td>5b</td>
      <td>1a</td>
      <td>1b</td>
    </tr>
    <tr>
      <td>15</td>
      <td>15c</td>
      <td>15d</td>
      <td>11c</td>
      <td>11d</td>
      <td>7c</td>
      <td>7d</td>
      <td>3c</td>
      <td>3d</td>
      <td>13c</td>
      <td>13d</td>
      <td>9c</td>
      <td>9d</td>
      <td>5c</td>
      <td>5d</td>
      <td>1c</td>
      <td>1d</td>
    </tr>
  </tbody>
</table>

**Table 13 – Transpose-16 Access pattern**
<table>
  <thead>
    <tr>
      <th><strong>Beat</strong></th>
      <th colspan="2"><strong>Source </strong><strong>Address block</strong></th>
      <th colspan="2"><strong>Destination Address Block</strong></th>
      <th><strong>Beat</strong></th>
      <th colspan="2"><strong>Source </strong><strong>Address block</strong></th>
      <th colspan="2"><strong>Destination Address Block</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>0</td>
      <td>0a</td>
      <td>0b</td>
      <td>0a</td>
      <td>0b</td>
      <td>16</td>
      <td>2a</td>
      <td>2b</td>
      <td>3a</td>
      <td>3b</td>
    </tr>
    <tr>
      <td>1</td>
      <td>1a</td>
      <td>1b</td>
      <td>1a</td>
      <td>1b</td>
      <td>17</td>
      <td>3a</td>
      <td>3b</td>
      <td>2a</td>
      <td>2b</td>
    </tr>
    <tr>
      <td>2</td>
      <td>0c</td>
      <td>0d</td>
      <td>0c</td>
      <td>0d</td>
      <td>18</td>
      <td>2c</td>
      <td>2d</td>
      <td>3c</td>
      <td>3d</td>
    </tr>
    <tr>
      <td>3</td>
      <td>1c</td>
      <td>1d</td>
      <td>1c</td>
      <td>1d</td>
      <td>19</td>
      <td>3c</td>
      <td>3d</td>
      <td>2c</td>
      <td>2d</td>
    </tr>
    <tr>
      <td>4</td>
      <td>4a</td>
      <td>4b</td>
      <td>4a</td>
      <td>4b</td>
      <td>20</td>
      <td>6a</td>
      <td>6b</td>
      <td>7a</td>
      <td>7b</td>
    </tr>
    <tr>
      <td>5</td>
      <td>5a</td>
      <td>5b</td>
      <td>5a</td>
      <td>5b</td>
      <td>21</td>
      <td>7a</td>
      <td>7b</td>
      <td>6a</td>
      <td>6b</td>
    </tr>
    <tr>
      <td>6</td>
      <td>4c</td>
      <td>4d</td>
      <td>4c</td>
      <td>4d</td>
      <td>22</td>
      <td>6c</td>
      <td>6d</td>
      <td>7c</td>
      <td>7d</td>
    </tr>
    <tr>
      <td>7</td>
      <td>5c</td>
      <td>5d</td>
      <td>5c</td>
      <td>5d</td>
      <td>23</td>
      <td>7c</td>
      <td>7d</td>
      <td>6c</td>
      <td>6d</td>
    </tr>
    <tr>
      <td>8</td>
      <td>8a</td>
      <td>8b</td>
      <td>8a</td>
      <td>8b</td>
      <td>24</td>
      <td>10a</td>
      <td>10b</td>
      <td>11a</td>
      <td>11b</td>
    </tr>
    <tr>
      <td>9</td>
      <td>9a</td>
      <td>9b</td>
      <td>9a</td>
      <td>9b</td>
      <td>25</td>
      <td>11a</td>
      <td>11b</td>
      <td>10a</td>
      <td>10b</td>
    </tr>
    <tr>
      <td>10</td>
      <td>8c</td>
      <td>8d</td>
      <td>8c</td>
      <td>8d</td>
      <td>26</td>
      <td>10c</td>
      <td>10d</td>
      <td>11c</td>
      <td>11d</td>
    </tr>
    <tr>
      <td>11</td>
      <td>9c</td>
      <td>9d</td>
      <td>9c</td>
      <td>9d</td>
      <td>27</td>
      <td>11c</td>
      <td>11d</td>
      <td>10c</td>
      <td>10d</td>
    </tr>
    <tr>
      <td>12</td>
      <td>12a</td>
      <td>12b</td>
      <td>12a</td>
      <td>12b</td>
      <td>28</td>
      <td>14a</td>
      <td>14b</td>
      <td>15a</td>
      <td>15b</td>
    </tr>
    <tr>
      <td>13</td>
      <td>13a</td>
      <td>13b</td>
      <td>13a</td>
      <td>13b</td>
      <td>29</td>
      <td>15a</td>
      <td>15b</td>
      <td>14a</td>
      <td>14b</td>
    </tr>
    <tr>
      <td>14</td>
      <td>12c</td>
      <td>12d</td>
      <td>12c</td>
      <td>12d</td>
      <td>30</td>
      <td>14c</td>
      <td>14d</td>
      <td>15c</td>
      <td>15d</td>
    </tr>
    <tr>
      <td>15</td>
      <td>13c</td>
      <td>13d</td>
      <td>13c</td>
      <td>13d</td>
      <td>31</td>
      <td>15c</td>
      <td>15d</td>
      <td>14c</td>
      <td>14d</td>
    </tr>
  </tbody>
</table>

What is not shown in detail is how the transpose works.  When the hardware performs the writes, it rearranges the read data as appropriate to do a matrix transpose.  Half of this data will come from data read by other beats, possibly in the future.  For example, data read in beat 6 is required for writes in beat 4 (and vice versa).  This data exchange is always between pairs of beats: beat\<N\> and beat\<N^2\>.  The hardware sequencer ensures that these exchange sequences are never interrupted by microthreads and are able to exchange data appropriately.

The sequencer will automatically skip beats which are not present in the matrix.  For example, when working on an 8x8 matrix, all beats other than 0, 2, 4, 6, 8 10, 12, and 14 will be skipped.  In general, as long as the matrix dimensions are a multiple of 8, pipeline utilization will be close to optimal.  In other cases, utilization goes down because fewer than 8 words can be read or written in a single cycle.

1-D DSRs require 1 of column or row to be 16 or less; the other can be of arbitrary size.  If the row length (i.e. the number of columns) is greater than 16, the “row-first” bit of the DSR must be set to 1.  In order to do a proper transpose, the destination and source operands should have opposite values in the “row-first” bit; this is not enforced by hardware, but the results are unlikely to be useful if the constraint is not followed.  The base address (plus index if WI is set) in the DSR is the upper left corner of the matrix.  Note that for purposes of address calculation, operands are 32-bits and any index register will be scaled accordingly. The length should be the total beat count required to do the transpose, times 4 (more on this later).  The stride in the DSR must be set to the row stride. i.e. the difference between the addresses of matrix elements \[0\]\[0\] and \[1\]\[0\].  

The width and the height of the matrix is specified by a combination of the DSR length field and the X and Y clip fields in **both** operands’ DSRs.  X-clip is always in the source operand’s DSR; Y-clip is always in the destination DSR.  X-clip clips the ROW length (i.e. the number of columns) of the source operand and the COLUMN size (i.e. the number of rows) of the destination operand.  Y-clip clips the COLUMN size (number of rows) of the source operand and the ROW size (number of columns) of the destination operand.  X-clip and Y-clip can take on values shown below:

**Table 13—X/Y-clip encodings**
| Encoding | Meaning |
| --- | --- |
| 0 | No clip |
| 1 | Clip 2 16-bit words |
| 2 | Clip 4 16-bit words |
| 3 | Clip 6 16-bit words |
| 4 | Clip 8 16-bit words |
| 5 | Clip 10 16-bit words |
| 6 | Clip 12 16-bit words |
| 7 | Clip 14 16-bit words |

The number of words to clip defines how many words to clip off the end of the source and destination matrices.   It should be equal to ((dim\_size % 16 == 0) ? 0 : (16 - dim\_size % 16)).  

Assuming a maximum matrix size of 16x16, the length field of the DSR is determined by the beat count, which can be calculated as follows:

- Round up both rows and columns to the next multiple of 8: r\_8 and c\_8
- Starting length value is r\_8 \* c\_8 / 2
- Calculate rp8 = rows % 8;  cp8 = cols % 8
- If rp8 x cp8 is 2x2, subtract 24
- If rp8 x cp8 ix 2x4, 4x2, or 4x4, subtract 16
- If rp8 x cp8 is 2x6 or 6x2, subtract 8

All possible encodings are show in the table below.  Matrix format in the table is ROWs x COLUMNs.

**Table 13 – X-Clip, Y-Clip, and length encodings for matrices 16x16 or smaller**
<table>
  <thead>
    <tr>
      <th>Matrix<br>Format</th>
      <th>X-Clip</th>
      <th>Y-clip</th>
      <th>Length</th>
      <th>Matrix<br>Format</th>
      <th>X-Clip</th>
      <th>Y-clip</th>
      <th>Length</th>
      <th>Matrix<br>Format</th>
      <th>X-Clip</th>
      <th>Y-clip</th>
      <th>Length</th>
      <th>Matrix<br>Format</th>
      <th>X-Clip</th>
      <th>Y-clip</th>
      <th>Length</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>2x2</td>
      <td>7</td>
      <td>7</td>
      <td>8</td>
      <td>6x2</td>
      <td>7</td>
      <td>5</td>
      <td>24</td>
      <td>10x2</td>
      <td>7</td>
      <td>3</td>
      <td>40</td>
      <td>14x2</td>
      <td>7</td>
      <td>1</td>
      <td>56</td>
    </tr>
    <tr>
      <td>2x4</td>
      <td>6</td>
      <td>7</td>
      <td>16</td>
      <td>6x4</td>
      <td>6</td>
      <td>5</td>
      <td>32</td>
      <td>10x4</td>
      <td>6</td>
      <td>3</td>
      <td>48</td>
      <td>14x4</td>
      <td>6</td>
      <td>1</td>
      <td>64</td>
    </tr>
    <tr>
      <td>2x6</td>
      <td>5</td>
      <td>7</td>
      <td>24</td>
      <td>6x6</td>
      <td>5</td>
      <td>5</td>
      <td>32</td>
      <td>10x6</td>
      <td>5</td>
      <td>3</td>
      <td>56</td>
      <td>14x6</td>
      <td>5</td>
      <td>1</td>
      <td>64</td>
    </tr>
    <tr>
      <td>2x8</td>
      <td>4</td>
      <td>7</td>
      <td>32</td>
      <td>6x8</td>
      <td>4</td>
      <td>5</td>
      <td>32</td>
      <td>10x8</td>
      <td>4</td>
      <td>3</td>
      <td>64</td>
      <td>14x8</td>
      <td>4</td>
      <td>1</td>
      <td>64</td>
    </tr>
    <tr>
      <td>2x10</td>
      <td>3</td>
      <td>7</td>
      <td>40</td>
      <td>6x10</td>
      <td>3</td>
      <td>5</td>
      <td>46</td>
      <td>10x10</td>
      <td>3</td>
      <td>3</td>
      <td>104</td>
      <td>14x10</td>
      <td>3</td>
      <td>1</td>
      <td>120</td>
    </tr>
    <tr>
      <td>2x12</td>
      <td>2</td>
      <td>7</td>
      <td>48</td>
      <td>6x12</td>
      <td>2</td>
      <td>5</td>
      <td>64</td>
      <td>10x12</td>
      <td>2</td>
      <td>3</td>
      <td>112</td>
      <td>14x12</td>
      <td>2</td>
      <td>1</td>
      <td>128</td>
    </tr>
    <tr>
      <td>2x14</td>
      <td>1</td>
      <td>7</td>
      <td>56</td>
      <td>6x14</td>
      <td>1</td>
      <td>5</td>
      <td>64</td>
      <td>10x14</td>
      <td>1</td>
      <td>3</td>
      <td>120</td>
      <td>14x14</td>
      <td>1</td>
      <td>1</td>
      <td>128</td>
    </tr>
    <tr>
      <td>2x16</td>
      <td>0</td>
      <td>7</td>
      <td>64</td>
      <td>6x16</td>
      <td>0</td>
      <td>5</td>
      <td>64</td>
      <td>10x16</td>
      <td>0</td>
      <td>3</td>
      <td>128</td>
      <td>14x16</td>
      <td>0</td>
      <td>1</td>
      <td>128</td>
    </tr>
    <tr>
      <td>4x2</td>
      <td>7</td>
      <td>6</td>
      <td>16</td>
      <td>8x2</td>
      <td>7</td>
      <td>4</td>
      <td>32</td>
      <td>12x2</td>
      <td>7</td>
      <td>2</td>
      <td>48</td>
      <td>16x2</td>
      <td>7</td>
      <td>0</td>
      <td>64</td>
    </tr>
    <tr>
      <td>4x4</td>
      <td>6</td>
      <td>6</td>
      <td>16</td>
      <td>8x4</td>
      <td>6</td>
      <td>4</td>
      <td>32</td>
      <td>12x4</td>
      <td>6</td>
      <td>2</td>
      <td>48</td>
      <td>16x4</td>
      <td>6</td>
      <td>0</td>
      <td>64</td>
    </tr>
    <tr>
      <td>4x6</td>
      <td>5</td>
      <td>6</td>
      <td>32</td>
      <td>8x6</td>
      <td>5</td>
      <td>4</td>
      <td>32</td>
      <td>12x6</td>
      <td>5</td>
      <td>2</td>
      <td>64</td>
      <td>16x6</td>
      <td>5</td>
      <td>0</td>
      <td>64</td>
    </tr>
    <tr>
      <td>4x8</td>
      <td>4</td>
      <td>6</td>
      <td>32</td>
      <td>8x8</td>
      <td>4</td>
      <td>4</td>
      <td>32</td>
      <td>12x8</td>
      <td>4</td>
      <td>2</td>
      <td>64</td>
      <td>16x8</td>
      <td>4</td>
      <td>0</td>
      <td>64</td>
    </tr>
    <tr>
      <td>4x10</td>
      <td>3</td>
      <td>6</td>
      <td>48</td>
      <td>8x10</td>
      <td>3</td>
      <td>4</td>
      <td>64</td>
      <td>12x10</td>
      <td>3</td>
      <td>2</td>
      <td>112</td>
      <td>16x10</td>
      <td>3</td>
      <td>0</td>
      <td>128</td>
    </tr>
    <tr>
      <td>4x12</td>
      <td>2</td>
      <td>6</td>
      <td>48</td>
      <td>8x12</td>
      <td>2</td>
      <td>4</td>
      <td>64</td>
      <td>12x12</td>
      <td>2</td>
      <td>2</td>
      <td>112</td>
      <td>16x12</td>
      <td>2</td>
      <td>0</td>
      <td>128</td>
    </tr>
    <tr>
      <td>4x14</td>
      <td>1</td>
      <td>6</td>
      <td>64</td>
      <td>8x14</td>
      <td>1</td>
      <td>4</td>
      <td>64</td>
      <td>12x14</td>
      <td>1</td>
      <td>2</td>
      <td>128</td>
      <td>16x14</td>
      <td>1</td>
      <td>0</td>
      <td>128</td>
    </tr>
    <tr>
      <td>4x16</td>
      <td>0</td>
      <td>6</td>
      <td>64</td>
      <td>8x16</td>
      <td>0</td>
      <td>4</td>
      <td>64</td>
      <td>12x16</td>
      <td>0</td>
      <td>2</td>
      <td>128</td>
      <td>16x16</td>
      <td>0</td>
      <td>0</td>
      <td>128</td>
    </tr>
  </tbody>
</table>

If either dimension is larger than 16, the following algorithm should be used:

- If the number of columns \> 16:
  - Col\_base = floor(num\_cols/16)
  - Col\_rem = num\_cols % 16
  - If number of rows \<= 8:
    - Base\_length = 64 \* col\_base
  - Else
    - Base\_length = 128 \* col\_base
  - Use previously defined algorithm to find incremental length, X-CLIP, and Y-CLIP for (rows x col\_rem) matrix.  If col\_rem is zero, incremental length and X-CLIP are zero. Y\_CLIP should be determined the same as for a (rows x 16) matrix.
  - Total length = base\_length + incremental\_length
- If the number of rows \> 16:
  - Row\_base = floor(num\_rows/16)
  - Row\_rem = num\_rows % 16
  - If number of columns \<= 8:
    - Base\_length = 64 \* row\_base
  - Else
    - Base\_length = 128 \* row\_base
  - Use previously defined algorithm to find incremental length, X-CLIP, and Y-CLIP for (row\_rem x col) matrix.  If row\_rem is zero, incremental length and Y-CLIP are zero. X\_CLIP should be determined the same as for a (16 x cols) matrix.
  - Total length = base\_length + incremental\_length

The hardware will then operate on 16x16 blocks as follows:

- The address field stored in the DSR is kept constant for the entire 16x16 block
- A hidden “beat” register is incremented for each phase of the transform, skipping beats that have no data associated with them because of X-CLIP and Y-CLIP.
- Addresses are calculated based on the base address, stride and beat.   can be used as a reference to determine exact access patterns.  Each column represents a single word.  Each row is separated by DSR stride.
- Data is exchanged appropriate for a transpose between the data path elements and between operations.  (For example, beat 0 and beat 2 need to exchange data to perform the full transpose.
- When elements are clipped such that only some words within a cycle are used, reads and writes of the unused words are skipped.
- The DSR length field is decremented by 4 at each beat, even if fewer than 4 words are read/written because of clipping.
- If a source DSR is in row-first order, the Y-CLIP value is always used (limits number of rows)
- If a source DSR is in column-first order, the X-clip value is always used (limits number of columns)
- If a destination DSR is in row-first order, the X-CLIP value is always (limits number of rows)
- If a destination DSR is in column-first order, the Y-clip value is always used (limits number of columns)
- When processing the last 16x16 block, both X-CLIP and Y-CLIP are used.  The hardware determines it is processing the last block when, at beat 0:
  - If source is row-first and Y-CLIP is 8 words or more, when remaining length \<= 64
  - If source is column-first and X-CLIP is 8 words or more, when remaining length \<= 64
  - Otherwise, when remaining length \<= 128
- DSRs operating in row-first order will have a constant value 16 added to their address register each time the beat wraps around.
- DSRs operating in column-first order will have stride\*16 added to their address register each time the beat wraps around (when moving to a new 16x16)

A matrix with both dimensions larger than 16 can be transposed using 2-D DSRs.   The Matrix is broken down into 16xC (row-first) or Rx16 (column-first) submatrices.  The final submatrix may have fewer than 16 rows (row-first)/columns (column-first).  Assuming an RxC matrix, Dimension-1 of the DSR is used for a 16XC (row-first) or Rx16 (column first) matrix.  Dimension 2 is used to fill out the other direction.

If an operand is in row-first mode, the dimension 1 length and stride are configured the same as a 1-D DSR length and stride if the source matrix size were 16 x \<cols\>.   In column-first mode, it should be as if the matrix size were \<rows\> x 16.  In both cases, length encoded in the DSR must be adjusted by -1 to account for the way dimension-1 length is encoded in a multi-D DSR.

If both the rows and columns are a multiple of 16, there is no special consideration needed.  Row-first or Column-first order can be used as described below.

If rows is a multiple of 16, but columns is not, it is generally preferred to use row-first order.  This is because the matrix can be broken down into an integral number of 16x\<cols\> submatrices, all of which are the same size.  Similarly, if columns is a multiple of 16, but number of rows is not, it is preferred to use column-first order.  In either case, the base address is set to the address of matrix element \[0\]\[0\], and the second dimension’s length is set to the number of 16x\<cols\> or \<rows\>x16 sub-matrices that need to be processed.  For a row-first matrix, the second dimension’s stride should be set to the difference between the address of the upper left corner of the submatrix starting on row 16 and the upper left corner of the last 16x16 (before clipping) on row 0.  The stride in the stride register must be scaled by ½ since the instruction is really a 32-bit instruction under the hood and the hardware will scale the stride by a factor of 2.  For a column-first matrix, it should be set to the difference between the address of the upper left corner of the element \[0\]\[16\] the and upper left corner of the last 16x16 (before clipping) on column 0 (This will generally be a negative value).  Again, the stride in the stride register should be scaled by ½.

If both rows and columns are not multiples of 16, it becomes a bit more complicated because the submatrices are not of uniform size no matter whether row-first or column-first order is chosen.  In this case, the submatrices must be processed backwards with the final odd-sized submatrix processed first.  In this case the length of the DSR is initialized for the size of the final (smaller) sub-matrix while the length reload value in the XDSR is configured with the length of the other sub-matrices.  For a row-first matrix, the starting address of the DSR is the address of the upper left corner of the final submatrix.  The stride of dimension 2 is the difference between the address of matrix element \[0\]\[0\] and the upper left corner of the final 16x16 (before clipping) on row 16. This will be a negative value.  For a column-first matrix, the starting address is the upper left corner of the final submatrix.  The stride for dimension 2 is the difference between the address of element \[0\]\[0\] of the matrix and the upper left corner of the final 16x16 (before clipping) of the second sub-matrix.  This will be a negative number.

When doing a row-first source matrix, the hardware will apply Y-clipping only while processing the first element of dimension 2 of the DSR (corresponding to the bottom-most sub-matrix).  When doing a column-first source matrix, the hardware will apply X-clipping only while processing the first element of dimension 2 of the DSR (corresponding to the right-most sub-matrix). 

While processing dimension 1, the instruction behaves the same as if it were a 1-D vector except that at the final element, the dim-2 stride is added to the address instead of the value that is normally added for a 1-D DSR.

3-D and 4-D vectors can be used to extend processing to higher-order dimensions if desired.  However, it will not be possible to use both X- and Y-CLIP in this case since that depends on an initial value of the length field in the DSR that is different from the reload value.

## TPZ32 – 32-bit transpose

**CASM assembler syntax:****  **One Source, One Dest

\[pred\] tpz32 \<dst32\> = \<src32\>

**Encoding:** 1src0/1src1

**Immediate encoding:**** **N/A

**SIMD exec****u****tion:** SIMD-4 (32-bit)

**Encoding restrictions:**

Destination must be of type \[ddsr\]; Source must be of type \[sdsr\].  Vector predication is not allowed. See below for additional restrictions on the types of DSRs supported. 

**Effect on flags:** None

**Description:**

Editor’s note: A longer version of the instruction description will be added at a later date which is mostly a copy-paste of tpz16.  For now, tpz32 is defined mostly by reference to tpz16 to avoid repetitive edits.

The TPZ32 instruction performs a transformation on an 8x8 matrix of 32-bit values.  It works mostly the same as the tpz16 instruction and the instruction page for TPZ16 should be referenced.

TPZ32 differs from TPZ16 as follows:

- The fundamental matrix size is 8x8 instead of 16x16
- Although a 32-cycle beat is used, beats where (beat % 4) is 2 or 3 are always skipped, so it effectively works on a 16-cycle beat.
- X-clip/Y-clip encodes number of 32-bit words clipped.
- Row stride must be a multiple of 2 32-bit words.  (Note that normal 2-D DSRs can be used with a MOV32 instruction to perform a 32-bit transpose at full efficiency when this constraint is not met.)

**Table 13 – 8x8 Matrix layout**
|  | 0 | 2 | 4 | 6 | 8 | 10 | 12 | 14 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | 4 | 8 | 12 | 2 | 6 | 10 | 14 |
| 2 | 4 | 0 | 12 | 8 | 6 | 2 | 14 | 10 |
| 4 | 8 | 12 | 0 | 4 | 10 | 14 | 2 | 6 |
| 6 | 12 | 8 | 4 | 0 | 14 | 10 | 6 | 2 |
| 8 | 3 | 7 | 11 | 15 | 1 | 5 | 9 | 13 |
| 10 | 7 | 3 | 15 | 11 | 5 | 1 | 13 | 9 |
| 12 | 11 | 15 | 3 | 7 | 9 | 13 | 1 | 5 |
| 14 | 15 | 11 | 7 | 3 | 13 | 9 | 5 | 1 |

**Table 13 – Transpose-32 Access pattern**
<table>
  <thead>
    <tr>
      <th><strong>Beat</strong></th>
      <th><strong>Source </strong><strong>Address block</strong></th>
      <th><strong>Destination Address Block</strong></th>
      <th><strong>Beat</strong></th>
      <th colspan="2"><strong>Source </strong><strong>Address block</strong></th>
      <th><strong>Destination Address Block</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>0</td>
      <td>0</td>
      <td>0</td>
      <td>16</td>
      <td colspan="2">2</td>
      <td>3</td>
    </tr>
    <tr>
      <td>1</td>
      <td>1</td>
      <td>1</td>
      <td>17</td>
      <td colspan="2">3</td>
      <td>2</td>
    </tr>
    <tr>
      <td>4</td>
      <td>4</td>
      <td>4</td>
      <td>20</td>
      <td colspan="2">6</td>
      <td>7</td>
    </tr>
    <tr>
      <td>5</td>
      <td></td>
      <td>5</td>
      <td>21</td>
      <td colspan="2">7</td>
      <td>6</td>
    </tr>
    <tr>
      <td>8</td>
      <td>8</td>
      <td>8</td>
      <td>24</td>
      <td>10</td>
      <td></td>
      <td>11</td>
    </tr>
    <tr>
      <td>9</td>
      <td>9</td>
      <td>9</td>
      <td>25</td>
      <td colspan="2">11</td>
      <td>10</td>
    </tr>
    <tr>
      <td>12</td>
      <td>12</td>
      <td>12</td>
      <td>28</td>
      <td colspan="2">14</td>
      <td>15</td>
    </tr>
    <tr>
      <td>13</td>
      <td>13</td>
      <td>13</td>
      <td>29</td>
      <td colspan="2">15</td>
      <td>14</td>
    </tr>
  </tbody>
</table>

**Table 13—X/Y-clip encodings**
| Encoding | Meaning |
| --- | --- |
| 0 | No clip |
| 1 | Clip 1 32-bit element |
| 2 | Clip 2 32-bit elements |
| 3 | Clip 3 32-bit elements |
| 4 | Clip 4 32-bit elements |
| 5 | Clip 5 32-bit elements |
| 6 | Clip 6 32-bit elements |
| 7 | Clip 7 32-bit elements |

Assuming a maximum matrix size of 8x8, the length field of the DSR is determined by the beat count, which can be calculated as follows:

- Round up both rows and columns to the next multiple of 4: r\_4 and c\_4
- Starting length value is r\_4 \* c\_4
- Calculate rp4 = rows % 4;  cp8 = cols % 4
- If rp8 x cp8 is 1x1, subtract 12
- If rp8 x cp8 ix 1x2, 2x1, or 2x2, subtract 8
- If rp8 x cp8 is 1x3 or 3x1, subtract 4

All possible encodings are show in the table below.  Matrix format in the table is ROWs x COLUMNs.

**Table 13 – X-Clip, Y-Clip, and length encodings for matrices 8x8 or smaller**
<table>
  <thead>
    <tr>
      <th>Matrix<br>Format</th>
      <th>X-Clip</th>
      <th>Y-clip</th>
      <th>Length</th>
      <th>Matrix<br>Format</th>
      <th>X-Clip</th>
      <th>Y-clip</th>
      <th>Length</th>
      <th>Matrix<br>Format</th>
      <th>X-Clip</th>
      <th>Y-clip</th>
      <th>Length</th>
      <th>Matrix<br>Format</th>
      <th>X-Clip</th>
      <th>Y-clip</th>
      <th>Length</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>1x1</td>
      <td>7</td>
      <td>7</td>
      <td>4</td>
      <td>3x1</td>
      <td>7</td>
      <td>5</td>
      <td>12</td>
      <td>5x1</td>
      <td>7</td>
      <td>3</td>
      <td>20</td>
      <td>7x1</td>
      <td>7</td>
      <td>1</td>
      <td>28</td>
    </tr>
    <tr>
      <td>1x2</td>
      <td>6</td>
      <td>7</td>
      <td>8</td>
      <td>3x2</td>
      <td>6</td>
      <td>5</td>
      <td>16</td>
      <td>5x2</td>
      <td>6</td>
      <td>3</td>
      <td>24</td>
      <td>7x2</td>
      <td>6</td>
      <td>1</td>
      <td>32</td>
    </tr>
    <tr>
      <td>1x3</td>
      <td>5</td>
      <td>7</td>
      <td>12</td>
      <td>3x3</td>
      <td>5</td>
      <td>5</td>
      <td>16</td>
      <td>5x3</td>
      <td>5</td>
      <td>3</td>
      <td>28</td>
      <td>7x3</td>
      <td>5</td>
      <td>1</td>
      <td>32</td>
    </tr>
    <tr>
      <td>1x4</td>
      <td>4</td>
      <td>7</td>
      <td>16</td>
      <td>3x4</td>
      <td>4</td>
      <td>5</td>
      <td>16</td>
      <td>5x4</td>
      <td>4</td>
      <td>3</td>
      <td>32</td>
      <td>7x4</td>
      <td>4</td>
      <td>1</td>
      <td>32</td>
    </tr>
    <tr>
      <td>1x5</td>
      <td>3</td>
      <td>7</td>
      <td>20</td>
      <td>3x5</td>
      <td>3</td>
      <td>5</td>
      <td>28</td>
      <td>5x5</td>
      <td>3</td>
      <td>3</td>
      <td>52</td>
      <td>7x5</td>
      <td>3</td>
      <td>1</td>
      <td>60</td>
    </tr>
    <tr>
      <td>1x6</td>
      <td>2</td>
      <td>7</td>
      <td>24</td>
      <td>3x6</td>
      <td>2</td>
      <td>5</td>
      <td>32</td>
      <td>5x6</td>
      <td>2</td>
      <td>3</td>
      <td>56</td>
      <td>7x6</td>
      <td>2</td>
      <td>1</td>
      <td>64</td>
    </tr>
    <tr>
      <td>1x7</td>
      <td>1</td>
      <td>7</td>
      <td>28</td>
      <td>3x7</td>
      <td>1</td>
      <td>5</td>
      <td>32</td>
      <td>5x7</td>
      <td>1</td>
      <td>3</td>
      <td>60</td>
      <td>7x7</td>
      <td>1</td>
      <td>1</td>
      <td>64</td>
    </tr>
    <tr>
      <td>1x8</td>
      <td>0</td>
      <td>7</td>
      <td>32</td>
      <td>3x8</td>
      <td>0</td>
      <td>5</td>
      <td>32</td>
      <td>5x8</td>
      <td>0</td>
      <td>3</td>
      <td>64</td>
      <td>7x8</td>
      <td>0</td>
      <td>1</td>
      <td>64</td>
    </tr>
    <tr>
      <td>2x1</td>
      <td>7</td>
      <td>6</td>
      <td>8</td>
      <td>4x1</td>
      <td>7</td>
      <td>4</td>
      <td>16</td>
      <td>6x1</td>
      <td>7</td>
      <td>2</td>
      <td>24</td>
      <td>8x1</td>
      <td>7</td>
      <td>0</td>
      <td>32</td>
    </tr>
    <tr>
      <td>2x2</td>
      <td>6</td>
      <td>6</td>
      <td>8</td>
      <td>4x2</td>
      <td>6</td>
      <td>4</td>
      <td>16</td>
      <td>6x2</td>
      <td>6</td>
      <td>2</td>
      <td>24</td>
      <td>8x2</td>
      <td>6</td>
      <td>0</td>
      <td>32</td>
    </tr>
    <tr>
      <td>2x3</td>
      <td>5</td>
      <td>6</td>
      <td>16</td>
      <td>4x3</td>
      <td>5</td>
      <td>4</td>
      <td>16</td>
      <td>6x3</td>
      <td>5</td>
      <td>2</td>
      <td>32</td>
      <td>8x3</td>
      <td>5</td>
      <td>0</td>
      <td>32</td>
    </tr>
    <tr>
      <td>2x4</td>
      <td>4</td>
      <td>6</td>
      <td>16</td>
      <td>4x4</td>
      <td>4</td>
      <td>4</td>
      <td>16</td>
      <td>6x4</td>
      <td>4</td>
      <td>2</td>
      <td>32</td>
      <td>8x4</td>
      <td>4</td>
      <td>0</td>
      <td>32</td>
    </tr>
    <tr>
      <td>2x5</td>
      <td>3</td>
      <td>6</td>
      <td>24</td>
      <td>4x5</td>
      <td>3</td>
      <td>4</td>
      <td>32</td>
      <td>6x5</td>
      <td>3</td>
      <td>2</td>
      <td>56</td>
      <td>8x5</td>
      <td>3</td>
      <td>0</td>
      <td>64</td>
    </tr>
    <tr>
      <td>2x6</td>
      <td>2</td>
      <td>6</td>
      <td>24</td>
      <td>4x6</td>
      <td>2</td>
      <td>4</td>
      <td>32</td>
      <td>6x6</td>
      <td>2</td>
      <td>2</td>
      <td>56</td>
      <td>8x6</td>
      <td>2</td>
      <td>0</td>
      <td>64</td>
    </tr>
    <tr>
      <td>2x7</td>
      <td>1</td>
      <td>6</td>
      <td>32</td>
      <td>4x7</td>
      <td>1</td>
      <td>4</td>
      <td>32</td>
      <td>6x7</td>
      <td>1</td>
      <td>2</td>
      <td>64</td>
      <td>8x7</td>
      <td>1</td>
      <td>0</td>
      <td>64</td>
    </tr>
    <tr>
      <td>2x8</td>
      <td>0</td>
      <td>6</td>
      <td>32</td>
      <td>4x8</td>
      <td>0</td>
      <td>4</td>
      <td>32</td>
      <td>6x8</td>
      <td>0</td>
      <td>2</td>
      <td>64</td>
      <td>8x8</td>
      <td>0</td>
      <td>0</td>
      <td>64</td>
    </tr>
  </tbody>
</table>

## UBLK – Unblock task or thread

**CASM assembler syntax:**  Single source operand

\[pred\] ublk \<src16\>

**Encoding:** 1src0/1src1

**Immediate encoding:** Integer

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions:**

Destination type must be None.

If src is from DSR, the length must be 1 or the DSR must be in single step mode. 

A bug in Schrodinger requires bit 13 of the instruction to be set if \<src16\> is a DSR operand.  This will allow all src1 DSRs to work, but only SRC0 DSRs 2, 3, 6, 7, 10, 11, 14, 15.  This does not apply to Heisenberg.

**Effect on flags:** None

**Description:**

Unblocks task or thread identified by the 6 lsbs of the source operand.  Values 0-7 are for tasks started from the input queues.  Values 8-30 are for self-activated tasks. Values 32-35 are used for RX DMA threads 0-3.  Values 40-43 are used for TX DMA threads 0-3.  Values 48-59 are used to unblock microthreads 0-11.  Other values are ignored.

Operands other than immediate will incur a pipeline stall of three cycles while the source operand is determined.

On Schrodinger, if a DSR operand is used, any unblock-on-terminate side effects will NOT take place.  This does not apply to Heisenberg.

If a DSR operand is used for the source operand and a DMA thread is being unblocked, any unblock-on-terminate side effect from the DSR operand which unblocks a DMA thread is ignored. 

## UMOV64 – move 64 bits of data using extended microthread ID

**CASM assembler syntax:  **One source, One destination, no flag operands

\[pred\] umov64 \<dst64\> = \<src64\>

**Encoding:**** **1src0, 1src1

**Immediate encoding:** N/A

**SIMD exec****u****tion:** SIMD-4

**Encoding restrictions: **

Destination type must be \[DSR\].

Source type must be \[DSR\]

Vector predication is not allowed (scalar predication is allowed)

**Effect on flags: ** 

None

**Description:**

```text
dst = src
```

Copies 64 bit data from source to destination.  8 is added to the microthread ID of the instruction when used with microthread DSR operands.  The UMOV\* instructions are the only instructions which can be used with extended microthreads 8-11.  This instruction cannot be used with microthreads 0-7.

## UTERM -- Terminate microthread

**CASM assembler syntax:  **One source operand

\[pred\] uterm imm6

**Encoding:**** **1src1

**Immediate encoding:** integer

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

Destination type must be None.

Src1 type must be immediate.

**Effect on flags: **

None

**Description:**

If the lower 6 bits of the immediate operand is in range 48-59, thread ID (imm6-48) is terminated if it is running.  If it is not running, a microthread fault is raised.  If the fault is unmasked, the error is unrecoverable except by external software using the configuration interface; if it is masked, execution continues as normal.

If the lower 6 bits of the immediate operand is in range 32-35, RX DMA thread ID (imm6-32) is deactivated.  If the imm6 operand is in range 40-43, TX DMA thread ID (imm6-40) is deactivated.  Before deactivation, and before any future instruction is allowed to execute, all prior instructions in the main pipeline which are incomplete but which could activate the same DMA thread are completed.

## XLAT4TO8 – 4-bit to 8-bit lookup

**CASM assembler syntax:  **One source, One destination, no flag operands

\[pred\] xlat4to8 \<dst32\> = \<src16\>

**Encoding:**** **1src0/1src1

**Immediate encoding:** Unsigned 8-bit integer

Only 8 bits of the immediate are used; the 9th bit is ignored.  The 8-bit immediate is replicated for the upper and lower halves of the 16-bit source.  i.e`.``:`` <src16>`` = {imm8, imm8}` 

**SIMD exec****u****tion:** SIMD-4

**Encoding restrictions: **

None

**Effect on flags: **

None

**Description:**

The four nibbles of the source operand are each used as in index into the processor’s 4-bit to 8-bit translation table. The configuration table is a set of 8 registers in configuration memory and must be initialized before executing this instruction.  When updating the translation table, there should be one “safe” instruction between the final write to to table and the first use of this instruction.

```text
dst[7:0] = lookup_table[src[3:0]]
dst[15:8] = lookup_table[src[7:4]]
dst[23:16] = lookup_table[src[11:8]]
dst[31:24] = lookup_table[src[15:12]]
```

## XOR64 – 64-bit bitwise XOR

**CASM assembler syntax:  **Two source, no flag operands

\[pred\] xor64 \<dst64\> = \<src0\_64\>, \<src1\_64\>

**Encoding:**** **2src, 2src-imm12

**Immediate encoding:** Integer

**SIMD exec****u****tion:** SIMD-2

**Encoding restrictions: **

None

**Effect on flags: **

None

**Description:**

```text
Dst = src0 ^ src1
```

## XP322FD – convert 32-bit signed integer to double precision floating-point

**CASM assembler syntax:  **One source, One destination, no flag operands

\[pred\] xp322fd \<dst64\> = \<src32\>

**Encoding:**** **1src0/1src1

**Immediate encoding:**  integer

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

None

**Effect on flags: **

None

**Description:**

The signed 32-bit integer source operand is converted to a double-precision floating point value.

## XP642FD – convert 64-bit signed integer to double precision floating-point

**CASM assembler syntax:  **One source, One destination, no flag operands

\[pred\] xp642fd \<dst64\> = \<src64\>

**Encoding:**** **1src0/1src1

**Immediate encoding:**  integer

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

None

**Effect on flags: **

The IEEE inexact flag may be set.

**Description:**

The signed 64-bit integer source operand is converted to a double-precision floating point value using the rounding mode in the floating-point control word.

## ZXTD1664 – Zero extend 16-bit integer to 64-bits.

**CASM assembler syntax:  **One source, One destination, no flag operands

\[pred\] zxtd1664 \<dst64\> = \<src\_16\>

**Encoding:**** **1src0/1src1

**Immediate encoding:** integer

**SIMD exec****u****tion:** SIMD-1

**Encoding restrictions: **

None

**Effect on flags: **

None

**Description:**

```text
dst[63:0] = zero_extend(src[15:0])
```

Note that while there is not an explict instruction to zero extend a 32-bit operand to 64 bits, a merge64 instruction can be used in all cases except for an immediate source operand.

```text
	merge32 <dst64> = 0, <src32>
```

# Deprecated instructions

The following instructions are legal on Schrodinger, but have been deprecated for Heisenberg:

- MEMSET32 (Replaced with SIMD-8 MOV32 or SIMD-16 MOV16)
- MERGES32 (formerly known as MERGE64, not to be confused with the new MERGE64 Heisenberg-only instruction).  Used for sparse-32bit on Schrodinger.  Sparse-32bit format changed on Heisenberg.
- MERGES32F (formerly known as MERGE64F.)  Used for sparse-32bit on Schrodinger.  Sparse-32bit format changed on Heisenberg.
- MERGEF.  Used in conjunction with Schrodinger’s transmit state machine.  Heisenberg’s transmit state machine uses different mechanisms.
- XMAC8.  XP8 deprecated on Heisenberg.  NOTE: Opcode reused for FMACE.
- XMUL8
- XADD8
- XSUB8
- XDP8
- XADD816
- XSQR8
- XSSQR8
- XPX162FH
- XPX162FS
- FH2XPX16
- FS2XPX16
- XP16STDPA
- XP162XP8D
- XP162XP8

# SIMD-32 operation

## Introduction to SIMD-32

Heisenberg supports SIMD-32 for a very limited set of operations.  This functionality is primarily intended to be used to accelerate dense matrix multiply operations.

Our typical method of performing matrix multiplies is to hold one source matrix resident in memory (e.g. activation matrix for weight streaming) and stream in a single row, one element at a time of the other matrix (weight matrix for weight streaming).  Accumulators corresponding to the streaming row elements are held in dcache.  On completion of the streaming row, the accumulators are moved to main memory for further processing and the dcache is reused for the next row.

Using the figure below as an example element (0,0) of the streaming source matrix is sent first, multiplied element-by-element by row 0 of the resident source matrix, with the result written to the destination matrix row 0.  This is followed by streaming element (0,1), multiplying by row 1 of the resident matrix, and adding to the previous values calculated for row 0 of the destination matrix.  This continues until element (0,7) is sent which finishes the destination row.  Processing then continues with streaming element (1,0) to begin row 1 of the destination matrix.

<table>
  <thead>
    <tr>
      <th colspan="8">Streaming source Matrix</th>
      <th></th>
      <th colspan="8">Resident source matrix</th>
      <th></th>
      <th colspan="8">Destination matrix</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>0,0</td>
      <td>0,1</td>
      <td>0,2</td>
      <td>0,3</td>
      <td>0,4</td>
      <td>0,5</td>
      <td>0,6</td>
      <td>0,7</td>
      <td></td>
      <td>0,0</td>
      <td>0,1</td>
      <td>0,2</td>
      <td>0,3</td>
      <td>0,4</td>
      <td>0,5</td>
      <td>0,6</td>
      <td>0,7</td>
      <td></td>
      <td>0,0</td>
      <td>0,1</td>
      <td>0,2</td>
      <td>0,3</td>
      <td>0,4</td>
      <td>0,5</td>
      <td>0,6</td>
      <td>0,7</td>
    </tr>
    <tr>
      <td>1,0</td>
      <td>1,1</td>
      <td>1,2</td>
      <td>1,3</td>
      <td>1,4</td>
      <td>1,5</td>
      <td>1,6</td>
      <td>1,7</td>
      <td></td>
      <td>1,0</td>
      <td>1,1</td>
      <td>1,2</td>
      <td>1,3</td>
      <td>1,4</td>
      <td>1,5</td>
      <td>1,6</td>
      <td>1,7</td>
      <td></td>
      <td>1,0</td>
      <td>1,1</td>
      <td>1,2</td>
      <td>1,3</td>
      <td>1,4</td>
      <td>1,5</td>
      <td>1,6</td>
      <td>1,7</td>
    </tr>
    <tr>
      <td>2,0</td>
      <td>2,1</td>
      <td>2,2</td>
      <td>2,3</td>
      <td>2,4</td>
      <td>2,5</td>
      <td>2,6</td>
      <td>2,7</td>
      <td></td>
      <td>2,0</td>
      <td>2,1</td>
      <td>2,2</td>
      <td>2,3</td>
      <td>2,4</td>
      <td>2,5</td>
      <td>2,6</td>
      <td>2,7</td>
      <td></td>
      <td>2,0</td>
      <td>2,1</td>
      <td>2,2</td>
      <td>2,3</td>
      <td>2,4</td>
      <td>2,5</td>
      <td>2,6</td>
      <td>2,7</td>
    </tr>
    <tr>
      <td>3,0</td>
      <td>3,1</td>
      <td>3,2</td>
      <td>3,3</td>
      <td>3,4</td>
      <td>3,5</td>
      <td>3,6</td>
      <td>3,7</td>
      <td rowspan="2">X</td>
      <td>3,0</td>
      <td>3,1</td>
      <td>3,2</td>
      <td>3,3</td>
      <td>3,4</td>
      <td>3,5</td>
      <td>3,6</td>
      <td>3,7</td>
      <td rowspan="2">=</td>
      <td>3,0</td>
      <td>3,1</td>
      <td>3,2</td>
      <td>3,3</td>
      <td>3,4</td>
      <td>3,5</td>
      <td>3,6</td>
      <td>3,7</td>
    </tr>
    <tr>
      <td>4,0</td>
      <td>4,1</td>
      <td>4,2</td>
      <td>4,3</td>
      <td>4,4</td>
      <td>4,5</td>
      <td>4,6</td>
      <td>4,7</td>
      <td>4,0</td>
      <td>4,1</td>
      <td>4,2</td>
      <td>4,3</td>
      <td>4,4</td>
      <td>4,5</td>
      <td>4,6</td>
      <td>4,7</td>
      <td>4,0</td>
      <td>4,1</td>
      <td>4,2</td>
      <td>4,3</td>
      <td>4,4</td>
      <td>4,5</td>
      <td>4,6</td>
      <td>4,7</td>
    </tr>
    <tr>
      <td>5,0</td>
      <td>5,1</td>
      <td>5,2</td>
      <td>5,3</td>
      <td>5,4</td>
      <td>5,5</td>
      <td>7,6</td>
      <td>5,7</td>
      <td></td>
      <td>5,0</td>
      <td>5,1</td>
      <td>5,2</td>
      <td>5,3</td>
      <td>5,4</td>
      <td>5,5</td>
      <td>7,6</td>
      <td>5,7</td>
      <td></td>
      <td>5,0</td>
      <td>5,1</td>
      <td>5,2</td>
      <td>5,3</td>
      <td>5,4</td>
      <td>5,5</td>
      <td>7,6</td>
      <td>5,7</td>
    </tr>
    <tr>
      <td>6,0</td>
      <td>6,1</td>
      <td>7,2</td>
      <td>6,3</td>
      <td>6,4</td>
      <td>6,5</td>
      <td>6,6</td>
      <td>6,7</td>
      <td></td>
      <td>6,0</td>
      <td>6,1</td>
      <td>7,2</td>
      <td>6,3</td>
      <td>6,4</td>
      <td>6,5</td>
      <td>6,6</td>
      <td>6,7</td>
      <td></td>
      <td>6,0</td>
      <td>6,1</td>
      <td>7,2</td>
      <td>6,3</td>
      <td>6,4</td>
      <td>6,5</td>
      <td>6,6</td>
      <td>6,7</td>
    </tr>
    <tr>
      <td>7,0</td>
      <td>7,1</td>
      <td>7,2</td>
      <td>7,3</td>
      <td>7,4</td>
      <td>7,5</td>
      <td>7,6</td>
      <td>7,7</td>
      <td></td>
      <td>7,0</td>
      <td>7,1</td>
      <td>7,2</td>
      <td>7,3</td>
      <td>7,4</td>
      <td>7,5</td>
      <td>7,6</td>
      <td>7,7</td>
      <td></td>
      <td>7,0</td>
      <td>7,1</td>
      <td>7,2</td>
      <td>7,3</td>
      <td>7,4</td>
      <td>7,5</td>
      <td>7,6</td>
      <td>7,7</td>
    </tr>
  </tbody>
</table>

In order to achieve SIMD-32 operation, it is required to stream in either 2 or 4 rows of the second matrix simultaneously, with 4 simultaneous rows expected to be the normal use case.  By processing multiple rows simultaneously, the read data of the first source matrix can be reused for 4 (or 2) computations, offering significant power savings.

In the case of two simultaneous streaming rows, (0,0) and (1,0) of the streaming matrix are sent at the same time.  Both are multiplied by row 0 of the resident matrix with the results written to row 0 and 1 of the destination matrix.  Elements (0,1) and (1,1) are sent next and multiplied by row 1 of the resident source matrix.

Similarly, when processing 4 elements, (0,0), (1,0), (2,0), and (3,0) are streamed simultaneously.  All 4 are multiplied by row 0 of the resident matrix with the destination for rows 0-3 stored in accumulators.

The primary benefit of working on multiple destination rows simultaneously is that the resident source matrix operand can be reused without having to re-read it.  This significantly lowers the power per flop.  The disadvantage is that it becomes more difficult to harvest sparsity efficiently.  We harvest sparsity by not sending streaming elements which are 0.  When processing multiple rows, we are limited in the operations which can be skipped.

## Using SIMD-32 instructions

SIMD-32 mode is enabled on only a small number of instructions.  These are currently limited to FMACH, FMAC48H, FMAC8H, and FMACHS.  Note that for FMAC48H, SIMD-32 is a misnomer since it is technically executing SIMD-16 because it uses a 64-bit src0 operand, but it is still using all of the datapaths; the term “SIMD-32” will continue to be used for this instruction when executing on all datapaths, however.

Modes are named \<a\>x\<b\>x\<c\> where \<a\> is the number of datapath slices per cycle for a streaming matrix element, \<b\> is the number of slice-groups used each cycle, and \<c\> is the total number of cycles used to process all groups.  \<a\> \* \<b\> is the total number of datapath slices used each cycle; \<b\> \* \<c\> is the number of simultaneous rows of the streaming matrix.  For simplicity, these are generally shortened to \<a\>x\<b\*c\>.  The three modes supported are 16x2x2 (16x4), 16x2x1 (16x2), and 8x4x1 (8x4).  Note that a datapath slice will execute two 8-bit operations, so for FMAC8H and FMAC48H, the number of operations executed is double what the naming would imply.

Special interleaved DSR formats are defined for the three different modes.   There are two variants of these DSR formats.  The normal variants can be used by any instruction and will access memory in an interleaved fashion using whatever SIMD width is possible.  The SIMD-32 variants of these DSR formats, when used by a destination operand, will cause the instruction to execute SIMD-32.  Only SIMD-32 capable instructions are allowed to use SIMD-32 interleaved DSRs as a destination.  Use of a SIMD-32 interleaved DSR by a source operand will not cause an instruction to execute SIMD-32.  However, if the instruction is in SIMD-32 mode (because of the destination operand) and the post-swap src0 operand is a DSR, the post-swap src0 operand is required to be the same type of interleaved DSR as the destination and will operate in SIMD-32 mode.  When used on the post-swap src1 operand of any instruction, or the post-swap src0 operand of a non-SIMD-32 instruction, it behaves as if a normal interleaved DSR were used.  See Section 15.2.1 for details of the three formats.

When executing an instruction in SIMD-32 mode, the following rules apply.

The destination must be completely in dcache and must use one of the SIMD-32 interleaved DSR formats.   Destination-same-as-src0 may be used if not swapping src0/src1; Destination-same-as-src1 may be used if swapping src0/src1.  In either case, the DSR must meet all the requirements of a SIMD-32 destination DSR.  In all cases, alignment requirements must be met.  8x4 and 16x2 mode operands must be 64-word aligned.  16x4 mode operands must be 128-word aligned.

The instruction must execute in normal mode.  Vector predication is not allowed, though scalar predication is.  

The lower dimension of the destination DSR’s length should be set to the vector length of a single row (minus 1 when encoded for hardware because the lower dimension lengths of a multi-d vector are always encoded as dim\_length-1).  The upper dimension length should typically be set to 1 if using the DSR to set overall vector length, or 0 otherwise.  If using some other operand to set the row length, the dimension-1 length in the DSR could optionally be set to 256 (255 encoded). Since normal mode operation is required, the DSR length is left unchanged, so, as long as it’s at least as long as the actual row length, instruction behavior will be the same.

The post-src0/src1 swap src0 operand must either be in dcache or a GPR or an immediate.  If in dcache, it must follow the same rules as the destination operand.

The post-src0/src1 swap src1 operand must either be in in main memory or a GPR or an immediate.  If in main memory, the operand must be SIMD-8 (SIMD-4 for FMAC48H) capable for 8x4 mode; It must be SIMD-16 (SIMD-8 for FMAC48H) capable for 16x2 and 16x4 mode.  In all cases, the DSR must be in normal mode or vector step mode.

If using a 4-D memory, or any type of padding skip or interleaved DSR for the src1 operand, it is required that the DSR remain in a state where it is SIMD-8 (SIMD-4 for FMAC48H) (8x4) or SIMD-16 (SIMD-8 for FMAC48H) (16x2/16x4) capable for all iterations of the instruction, with the exception of the last cycle of a vector which is not a multiple of 8/16  (4/8 for FMAC48H) elements in length, where it may be SIMD-limited to the number of operands remaining.  (e.g. an 8x4 FMAC16 instruction operating on a 27-element row may have operands that limit the final cycle to SIMD-3, though the first 3 cycles must be able to execute SIMD-8.)

If the src1 DSR operand is used to set vector length, the total length should be equal to the length of a single row.  (i.e. the total number of operations performed divided by the number of rows).

When DSR length and address are updated, they are adjusted according to the number of operations for a single row, **not** by the total number of operations.  In 8x4 mode, for example, this means the DSR length is typically decremented by 8 (4 for FMAC48H) except in the final cycle where it may be decremented by less if the length is not a multiple of 8 (4 for FMAC48H).  Similarly, in 8x4 mode, the address is typically updated as if 8 (4 for FMAC48H) operands were consumed.  The interleave-mode DSRs will correctly align for the next set of operands in this case.

When executing a 16x4 instruction, each operation normally requires two cycles to execute.  Two rows are done the first cycle and the other two in the second cycle.  In this case, the two cycles are always atomic (no other instruction can interrupt them).  DSR updates happen at the end of the second cycle.  For FMAC48H instructions, the codebook index update also happens at the end of the second cycle.

### Mapping to hardware

When executing SIMD-32 instructions, an additional set of 16 execution units is used.  These are much more limited in capability than the primary set of execution units.  As a result, they operate at lower power.

The additional set of 16 execution units are bolted on the side like a wart, and are, in fact referred to as “the wart.”

The wart datapath always reads src0 from dcache or GPR or immediate, always writes the dcache, and always reads src1 from main memory, GPR, or immediate.  The dcache operands are restricted to a small number of alignment possibilities, minimizing the interconnect between dcache and the wart.  The src1 memory operand is always the same value used by the main datapath and must always be 2-word (8x4 mode) or 16-word (2-word for FMAC48H) (16x4 or 16x2 mode) aligned.

#### 16x2 mode

This mode processes only two simultaneous rows, allocating 16 datapath slices to each row.  This mode is not as power-efficient as 16x4 or 8x4 but may be useful when the dcache is too small for 16x4 or 8x4.

For FMACH and FMACHS, Regfile\[src2\]\[15:0\] will be used on the main datapath; Regfile\[src2\]\[31:16\] will be used on the wart datapath.

For FMAC8H and FMAC48H, Regfile\[src2\]\[7:0\] will be used on the main datapath and Regfile\[src2\]\[15:8\] will be used on the wart datapath.

Operand assignment to datapaths is shown in the table below for a 48-column resident matrix on src1.

**Table 15: Operand assignment to datapath for 16x2**
<table>
  <thead>
    <tr>
      <th><strong>Cycle</strong></th>
      <th><strong>Operand</strong></th>
      <th><strong>Main 0-7</strong></th>
      <th><strong>Main 8-15</strong></th>
      <th><strong>Wart 0-7</strong></th>
      <th><strong>Wart 8-15</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td rowspan="3">0</td>
      <td>Src 0/Dest</td>
      <td colspan="2">Row A Accumulator 0-15</td>
      <td colspan="2">Row B Accumulator 0-15</td>
    </tr>
    <tr>
      <td>Src 1</td>
      <td colspan="2">Memory source matrix 0-15</td>
      <td colspan="2">Memory source matrix 0-15</td>
    </tr>
    <tr>
      <td>Src 2</td>
      <td colspan="2">Streaming source element A</td>
      <td colspan="2">Streaming source element B</td>
    </tr>
    <tr>
      <td rowspan="3">1</td>
      <td>Src 0/Dest</td>
      <td colspan="2">Row A Accumulator 16-31</td>
      <td colspan="2">Row B Accumulator 16-31</td>
    </tr>
    <tr>
      <td>Src 1</td>
      <td colspan="2">Memory source matrix 16-31</td>
      <td colspan="2">Memory source matrix 16-31</td>
    </tr>
    <tr>
      <td>Src 2</td>
      <td colspan="2">Streaming source element A</td>
      <td colspan="2">Streaming source element B</td>
    </tr>
    <tr>
      <td rowspan="3">2</td>
      <td>Src 0/Dest</td>
      <td colspan="2">Row A Accumulator 32-47</td>
      <td colspan="2">Row B Accumulator 32-47</td>
    </tr>
    <tr>
      <td>Src 1</td>
      <td colspan="2">Memory source matrix 32-47</td>
      <td colspan="2">Memory source matrix 32-47</td>
    </tr>
    <tr>
      <td>Src 2</td>
      <td colspan="2">Streaming source element A</td>
      <td colspan="2">Streaming source element B</td>
    </tr>
  </tbody>
</table>

The allocation of dcache memory when it contains a 75-element 16-bit or 32-bit tensor is shown in the first two tables below.  Allocation for a 37-element 64-bit tensor is shown in the third table. Note that rows are always padded out to 32 words regardless of operand size, so the number of padding elements differs depending on operand size. 

**Table 15: 16x2 dcache allocation for 16-bit 75-element tensor**
| **Cycle number** | **Row index** | **Main datapath addresses** | **Wart datapath Addresses** |
| --- | --- | --- | --- |
| 1 | 0-15 | 0-15 (Row A) | 32-47 (Row B) |
| 2 | 16-31 | 16-31(Row A) | 48-63 (Row B) |
| 3 | 32-47 | 64-79(Row A) | 96-111 (Row B) |
| 4 | 48-63 | 80-95(Row A) | 112-127(Row B) |
| 5 | 64-74 (11 elements) | 128-138(Row A) | 160-170(Row B) |
| N/A | 75-95 ( 21 elements of padding) | 139-159(Row A padding) | 171-191(Row B padding) |

**Table 15: 16x2 dcache allocation for 32-bit 75-element tensor**
| **Cycle number** | **Row index** | **Main datapath addresses** | **Wart datapath Addresses** |
| --- | --- | --- | --- |
| 1 | 0-15 | 0-31 (Row A) | 32-63 (Row B) |
| 2 | 16-31 | 64-95(Row A) | 96-127 (Row B) |
| 3 | 32-47 | 128-159(Row A) | 160-191(Row B) |
| 4 | 48-63 | 192-223(Row A) | 224-255(Row B) |
| 5 | 64-74 (11 elements) | 256-277(Row A) | 288-309(Row B) |
| N/A | 75-79 (5 elements of padding) | 278-287(Row A padding) | 310-319(Row B padding) |

**Table 15: dcache allocation for 64-bit 37-element tensor**
| **Cycle number** | **Row index** | **Main datapath addresses** | **Wart datapath Addresses** |
| --- | --- | --- | --- |
| 1 | 0-7 | 0-31 (Row A) | 32-63 (Row B) |
| 2 | 8-15 | 64-95(Row A) | 96-127 (Row B) |
| 3 | 16-23 | 128-159(Row A) | 160-191(Row B) |
| 4 | 24-31 | 192-223(Row A) | 224-255(Row B) |
| 5 | 32-37 (6 elements) | 256-279(Row A) | 288-311(Row B) |

#### 16x4 mode

This mode processes four simultaneous rows, allocating 16 datapath slices to each row and using 2 cycles to process all four rows.  The disadvantage of this mode over 8x4x1 is that src1 addresses must be 16-word aligned (not applicable to FMAC48H which retains 2-word alignment requirements) and operation length should be a multiple of 16 to achieve full utilization whereas 8x4x1 requires only 2-word alignment and multiples of 8.  The advantage of this mode is that it is likely to be more performant when using sparsity since cycles can be skipped in most cases when two or more of the src2 operand values are zero.

For FMACH and FMACHS, Regfile\[src2\_id\]\[15:0\] will be used on the main datapath in the first cycle; Regfile\[src2\_id\]\[31:16\] will be used on the wart datapath in the first cycle.  Regfile\[src2\]\[47:32\] will be used on the main datapath in the second cycle; Regfile\[src2\]\[63:48\] will be used on the wart datapath in the second cycle.  

For FMACH8 and FMAC48H, Regfile\[src2\_id\]\[7:0\] will be used on the main datapath in the first cycle; Regfile\[src2\_id\]\[15:8\] will be used on the wart datapath in the first cycle.  Regfile\[src2\_id\]\[23:16\] will be used on the main datapath in the second cycle; Regfile\[src2\_id\]\[31:24\] will be used on the wart datapath in the second cycle.  

**Table 15: Operand assignment to datapath for 16x4**
<table>
  <thead>
    <tr>
      <th><strong>Cycle</strong></th>
      <th><strong>Operand</strong></th>
      <th><strong>Main 0-7</strong></th>
      <th><strong>Main 8-15</strong></th>
      <th><strong>Wart 0-7</strong></th>
      <th><strong>Wart 8-15</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td rowspan="3">0</td>
      <td>Src 0/Dest</td>
      <td colspan="2">Row A Accumulator 0-15</td>
      <td colspan="2">Row B Accumulator 0-15</td>
    </tr>
    <tr>
      <td>Src 1</td>
      <td colspan="2">Memory source matrix 0-15</td>
      <td colspan="2">Memory source matrix 0-15</td>
    </tr>
    <tr>
      <td>Src 2</td>
      <td colspan="2">Streaming source element A</td>
      <td colspan="2">Streaming source element B</td>
    </tr>
    <tr>
      <td rowspan="3">1</td>
      <td>Src 0/Dest</td>
      <td colspan="2">Row C Accumulator 0-15</td>
      <td colspan="2">Row D Accumulator 0-15</td>
    </tr>
    <tr>
      <td>Src 1</td>
      <td colspan="2">Memory source matrix 0-15</td>
      <td colspan="2">Memory source matrix 0-15</td>
    </tr>
    <tr>
      <td>Src 2</td>
      <td colspan="2">Streaming source element C</td>
      <td colspan="2">Streaming source element D</td>
    </tr>
    <tr>
      <td rowspan="3">2</td>
      <td>Src 0/Dest</td>
      <td colspan="2">Row A Accumulator 16-32</td>
      <td colspan="2">Row B Accumulator 16-32</td>
    </tr>
    <tr>
      <td>Src 1</td>
      <td colspan="2">Memory source matrix 16-32</td>
      <td colspan="2">Memory source matrix 16-32</td>
    </tr>
    <tr>
      <td>Src 2</td>
      <td colspan="2">Streaming source element A</td>
      <td colspan="2">Streaming source element B</td>
    </tr>
    <tr>
      <td rowspan="3">3</td>
      <td>Src 0/Dest</td>
      <td colspan="2">Row C Accumulator 16-31</td>
      <td colspan="2">Row D Accumulator 16-31</td>
    </tr>
    <tr>
      <td>Src 1</td>
      <td colspan="2">Memory source matrix 16-31</td>
      <td colspan="2">Memory source matrix 16-31</td>
    </tr>
    <tr>
      <td>Src 2</td>
      <td colspan="2">Streaming source element C</td>
      <td colspan="2">Streaming source element D</td>
    </tr>
    <tr>
      <td rowspan="3">4</td>
      <td>Src 0/Dest</td>
      <td colspan="2">Row A Accumulator 32-47 </td>
      <td colspan="2">Row B Accumulator 32-47</td>
    </tr>
    <tr>
      <td>Src 1</td>
      <td colspan="2">Memory source matrix 32-47</td>
      <td colspan="2">Memory source matrix 32-47</td>
    </tr>
    <tr>
      <td>Src 2</td>
      <td colspan="2">Streaming source element A</td>
      <td colspan="2">Streaming source element B</td>
    </tr>
    <tr>
      <td rowspan="3">5</td>
      <td>Src 0/Dest</td>
      <td colspan="2">Row C Accumulator 32-47</td>
      <td colspan="2">Row D Accumulator 32-47</td>
    </tr>
    <tr>
      <td>Src 1</td>
      <td colspan="2">Memory source matrix 32-47</td>
      <td colspan="2">Memory source matrix 32-47</td>
    </tr>
    <tr>
      <td>Src 2</td>
      <td colspan="2">Streaming source element C</td>
      <td colspan="2">Streaming source element D</td>
    </tr>
  </tbody>
</table>

The allocation of dcache memory when it contains a 75-element 16-bit, 59-element 32-bit, or 28-element 64-bit tensor is shown in the three tables below.  Note that rows are always padded out to 32 words regardless of operand size, so the number of padding elements differs depending on operand size.

**Table 15: 16x4 dcache allocation for a 16-bit, 75-element tensor**
| **Cycle number** | **Row index** | **Main datapath addresses** | **Wart datapath Addresses** |
| --- | --- | --- | --- |
| 1 | 0-15 | 0-15 (Row A) | 32-47 (Row B) |
| 2 | 0-15 | 64-79 (Row C) | 96-111 (Row D) |
| 3 | 16-31 | 16-31 (Row A) | 48-63 (Row B) |
| 4 | 16-31 | 80-95 (Row C) | 112-127 (Row D) |
| 5 | 32-47 | 128-143 (Row A) | 160-176 (Row B) |
| 6 | 32-47 | 192-207 (Row C) | 224-239 (Row D) |
| 7 | 48-63 | 144-159 (Row A) | 177-191 (Row B) |
| 8 | 48-63 | 208-223 (Row C) | 240-255 (Row D) |
| 9 | 64-74 (11 elements) | 256-266 (Row A) | 288-298 (Row B) |
| 10 | 64-74 (11 elements) | 320-330 (Row C) | 352-362 (Row D) |
| N/A | 75-95 (21 elements of padding) | 267-287 (Row A padding) | 299-319 (Row B padding) |
| N/A | 75-95 (21 elements of padding) | 331-351 (Row C padding) | 363-383 (Row D padding) |

**Table 15: 16x4 dcache allocation for a 32-bit, 59-element tensor**
| **Cycle number** | **Row index** | **Main datapath addresses** | **Wart datapath Addresses** |
| --- | --- | --- | --- |
| 1 | 0-15 | 0-31 (Row A) | 32-63 (Row B) |
| 2 | 0-15 | 64-95 (Row C) | 96-127 (Row D) |
| 3 | 16-31 | 128-159 (Row A) | 160-191 (Row B) |
| 4 | 16-31 | 191-223 (Row C) | 224-255 (Row D) |
| 5 | 32-47 | 256-287 (Row A) | 288-319 (Row B) |
| 6 | 32-47 | 320-351 (Row C) | 352-383 (Row D) |
| 9 | 48-58 (11 elements) | 384-405 (Row A) | 416-437 (Row B) |
| 10 | 48-58 (11 elements) | 448-469 (Row C) | 480-501 (Row D) |
| N/A | 59-63 (5 elements of padding) | 406-415 (Row A padding) | 438-447 (Row B padding) |
| N/A | 59-63 (5 elements of padding) | 470-479 (Row C padding) | 502-511 (Row D padding) |

**Table 15: 16x4 dcache allocation for a 64-bit, 28-element tensor**
| **Cycle number** | **Row index** | **Main datapath addresses** | **Wart datapath Addresses** |
| --- | --- | --- | --- |
| 1 | 0-7 | 0-31 (Row A) | 32-63 (Row B) |
| 2 | 0-7 | 64-95 (Row C) | 96-127 (Row D) |
| 3 | 8-15 | 128-159 (Row A) | 160-191 (Row B) |
| 4 | 8-15 | 191-223 (Row C) | 224-255 (Row D) |
| 5 | 16-23 | 256-287 (Row A) | 288-319 (Row B) |
| 6 | 16-23 | 320-351 (Row C) | 352-383 (Row D) |
| 9 | 24-27 (4 elements) | 384-399 (Row A) | 416-431 (Row B) |
| 10 | 24-27 (4 elements) | 448-463 (Row C) | 480-495 (Row D) |
| N/A | 28-31 (4 elements of padding) | 400-415 (Row A padding) | 432-447 (Row B padding) |
| N/A | 28-31 (4 elements of padding) | 464-479 (Row C padding) | 496-511 (Row D padding) |

#### 8x4 mode

This mode processes four simultaneous rows, allocating 8 datapath slices to each row using only a single cycle to process all four rows.

For FMACH and FMACHS, Regfile\[src2\_id\]\[15:0\] will be used on the lower half of the main; Regfile\[src2\_id\]\[31:16\] will be used on the upper half of the main datapath.  Regfile\[src2\]\[47:32\] will be used on the lower half of the wart datapath; Regfile\[src2\]\[63:48\] will be used on the upper half of the wart datapath.  

For FMAC8H and FMAC48H, Regfile\[src2\_id\]\[7:0\] will be used on the lower half of the main; Regfile\[src2\_id\]\[15:8\] will be used on the upper half of the main datapath.  Regfile\[src2\]\[23:16\] will be used on the lower half of the wart datapath; Regfile\[src2\]\[31:24\] will be used on the upper half of the wart datapath.  

**Table 15: Operand assignment to datapath for 8x4**
<table>
  <thead>
    <tr>
      <th><strong>Cycle</strong></th>
      <th><strong>Operand</strong></th>
      <th><strong>Main 0-7</strong></th>
      <th><strong>Main 8-15</strong></th>
      <th><strong>Wart 0-7</strong></th>
      <th><strong>Wart 8-15</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td rowspan="3">0</td>
      <td>Src 0/Dest</td>
      <td>Row A Acc 0-7</td>
      <td>Row B Acc 0-7</td>
      <td>Row C Acc 0-7</td>
      <td>Row D Acc 0-7</td>
    </tr>
    <tr>
      <td>Src 1</td>
      <td>Mem src 0-7</td>
      <td>Mem src 0-7</td>
      <td>Mem src 0-7</td>
      <td>Mem src 0-7</td>
    </tr>
    <tr>
      <td>Src 2</td>
      <td>Streaming src A</td>
      <td>Streaming src B</td>
      <td>Streaming src C</td>
      <td>Streaming src D</td>
    </tr>
    <tr>
      <td rowspan="3">1</td>
      <td>Src 0/Dest</td>
      <td>Row A Acc 8-15</td>
      <td>Row B Acc 8-15</td>
      <td>Row C Acc 8-15</td>
      <td>Row D Acc 8-15</td>
    </tr>
    <tr>
      <td>Src 1</td>
      <td>Mem src 8-15</td>
      <td>Mem src 8-15</td>
      <td>Mem src 8-15</td>
      <td>Mem src 8-15</td>
    </tr>
    <tr>
      <td>Src 2</td>
      <td>Streaming src A</td>
      <td>Streaming src B</td>
      <td>Streaming src C</td>
      <td>Streaming src D</td>
    </tr>
    <tr>
      <td rowspan="3">2</td>
      <td>Src 0/Dest</td>
      <td>Row A Acc 16-23</td>
      <td>Row B Acc 16-23</td>
      <td>Row C Acc 16-23</td>
      <td>Row D Acc 16-23</td>
    </tr>
    <tr>
      <td>Src 1</td>
      <td>Mem src 16-23</td>
      <td>Mem src 16-23</td>
      <td>Mem src 16-23</td>
      <td>Mem src 16-23</td>
    </tr>
    <tr>
      <td>Src 2</td>
      <td>Streaming src A</td>
      <td>Streaming src B</td>
      <td>Streaming src C</td>
      <td>Streaming src D</td>
    </tr>
  </tbody>
</table>

The allocation of dcache memory when it contains a 35-element 16-bit or 32-bit tensor is shown in the first two tables below.  The third table below shows a 17-element 64-bit tensor.  Note that rows are always padded out to 16 words regardless of operand size, so the number of padding elements differs depending on operand size.

**Table 15: 8x4 dcache allocation for a 16-bit, 35-element tensor**
<table>
  <thead>
    <tr>
      <th><strong>Cycle number</strong></th>
      <th><strong>Row index</strong></th>
      <th><strong>Main datapath</strong><br><strong> 0-7 addresses</strong></th>
      <th><strong>Main datapath</strong><br><strong>8-15 addresses</strong></th>
      <th><strong>Wart datapath</strong><br><strong>0-7 </strong><strong>a</strong><strong>ddresses</strong></th>
      <th><strong>Wart datapath</strong><br><strong>8-15</strong><strong> addresses</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>1</td>
      <td>0-7</td>
      <td>0-7 (Row A)</td>
      <td>16-23 (Row B)</td>
      <td>32-39 (Row B)</td>
      <td>48-55 (Row D)</td>
    </tr>
    <tr>
      <td>2</td>
      <td>8-15</td>
      <td>8-15 (Row A)</td>
      <td>24-31 (Row B)</td>
      <td>40-47 (Row B)</td>
      <td>56-63 (Row D)</td>
    </tr>
    <tr>
      <td>3</td>
      <td>16-23</td>
      <td>64-71 (Row A)</td>
      <td>80-87 (Row B)</td>
      <td>96-103 (Row B)</td>
      <td>112-119 (Row D)</td>
    </tr>
    <tr>
      <td>4</td>
      <td>24-31</td>
      <td>72-79 (Row A)</td>
      <td>88-95 (Row B)</td>
      <td>104-111 (Row B)</td>
      <td>120-127 (Row D)</td>
    </tr>
    <tr>
      <td>5</td>
      <td>32-34<br>(3 elements)</td>
      <td>128-130(Row A)<br>3 elements</td>
      <td>144-146 (Row B)<br>3 elements</td>
      <td>160-162(Row B)<br>3 elements</td>
      <td>176-178 (Row D)<br>3 elements</td>
    </tr>
    <tr>
      <td>N/A</td>
      <td>35-47<br>(13 elements of padding)</td>
      <td>131-143 <br>(Row A padding)</td>
      <td>147-159<br>(Row B padding)</td>
      <td>163-175<br>(Row C padding)</td>
      <td>179-207<br>(Row D padding)</td>
    </tr>
  </tbody>
</table>

**Table 15: 8x4 dcache allocation for a 32-bit, 35-element tensor**
<table>
  <thead>
    <tr>
      <th><strong>Cycle number</strong></th>
      <th><strong>Row index</strong></th>
      <th><strong>Main datapath</strong><br><strong> 0-7 addresses</strong></th>
      <th><strong>Main datapath</strong><br><strong>8-15 addresses</strong></th>
      <th><strong>Wart datapath</strong><br><strong>0-7 addresses</strong></th>
      <th><strong>Wart datapath</strong><br><strong>8-15 addresses</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>1</td>
      <td>0-7</td>
      <td>0-15 (Row A)</td>
      <td>16-31 (Row B)</td>
      <td>32-47 (Row B)</td>
      <td>48-63 (Row D)</td>
    </tr>
    <tr>
      <td>2</td>
      <td>8-15</td>
      <td>64-79 (Row A)</td>
      <td>80-95 (Row B)</td>
      <td>96-111 (Row B)</td>
      <td>112-127 (Row D)</td>
    </tr>
    <tr>
      <td>3</td>
      <td>16-23</td>
      <td>128-143 (Row A)</td>
      <td>144-159 (Row B)</td>
      <td>160-175 (Row B)</td>
      <td>176-191 (Row D)</td>
    </tr>
    <tr>
      <td>4</td>
      <td>24-31</td>
      <td>192-207 (Row A)</td>
      <td>208-223 (Row B)</td>
      <td>224-239 (Row B)</td>
      <td>240-255 (Row D)</td>
    </tr>
    <tr>
      <td>5</td>
      <td>32-34<br>(3 elements)</td>
      <td>256-261(Row A)<br>3 elements</td>
      <td>272-277 (Row B)<br>3 elements</td>
      <td>288-293(Row B)<br>3 elements</td>
      <td>304-309 (Row D)<br>3 elements</td>
    </tr>
    <tr>
      <td>N/A</td>
      <td>35-39<br>(5 elements of padding)</td>
      <td>262-271 <br>(Row A padding)</td>
      <td>278-287<br>(Row B padding)</td>
      <td>294-303<br>(Row C padding)</td>
      <td>310-319<br>(Row D padding)</td>
    </tr>
  </tbody>
</table>

**Table 15: 8x4 dcache allocation for a 64-bit, 17-element tensor**
<table>
  <thead>
    <tr>
      <th><strong>Cycle number</strong></th>
      <th><strong>Row index</strong></th>
      <th><strong>Main datapath</strong><br><strong> 0-7 addresses</strong></th>
      <th><strong>Main datapath</strong><br><strong>8-15 addresses</strong></th>
      <th><strong>Wart datapath</strong><br><strong>0-7 addresses</strong></th>
      <th><strong>Wart datapath</strong><br><strong>8-15 addresses</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>1</td>
      <td>0-3</td>
      <td>0-15 (Row A)</td>
      <td>16-31 (Row B)</td>
      <td>32-47 (Row B)</td>
      <td>48-63 (Row D)</td>
    </tr>
    <tr>
      <td>2</td>
      <td>4-7</td>
      <td>64-79 (Row A)</td>
      <td>80-95 (Row B)</td>
      <td>96-111 (Row B)</td>
      <td>112-127 (Row D)</td>
    </tr>
    <tr>
      <td>3</td>
      <td>8-11</td>
      <td>128-143 (Row A)</td>
      <td>144-159 (Row B)</td>
      <td>160-175 (Row B)</td>
      <td>176-191 (Row D)</td>
    </tr>
    <tr>
      <td>4</td>
      <td>12-15</td>
      <td>192-207 (Row A)</td>
      <td>208-223 (Row B)</td>
      <td>224-239 (Row B)</td>
      <td>240-255 (Row D)</td>
    </tr>
    <tr>
      <td>5</td>
      <td>16<br>(1 element)</td>
      <td>256-259(Row A)<br>3 elements</td>
      <td>272-275 (Row B)<br>3 elements</td>
      <td>288-291(Row B)<br>3 elements</td>
      <td>304-307 (Row D)<br>3 elements</td>
    </tr>
    <tr>
      <td>N/A</td>
      <td>35-39<br>(3 elements of padding)</td>
      <td>260-271 <br>(Row A padding)</td>
      <td>276-287<br>(Row B padding)</td>
      <td>292-303<br>(Row C padding)</td>
      <td>308-319<br>(Row D padding)</td>
    </tr>
  </tbody>
</table>

### Sparsity and SIMD-32

For all three modes, when the destination DSR type is encoded as same-as-src0 (no s0/s1 swap) or same-as-src1 (s0/s1 swap enabled), if any of the src2 operands are floating-point zero (either +0 or -0), the MAC operations corresponding to that src2 value will not be executed and no value written back.  This allows reduced power operation when sparsity is present. See Section 31 for more details.  

In the case of the 16x4 mode, if the hardware is able to determine sufficiently far in advance that the src2 operands are zero, it will optimize the order of operations in order to further save power and possibly skip unneeded execution cycles.  Recall that the normal operation is Row A on the main datapath, and Row B on the wart datapath, followed by Row C on the main datapath and row D on the wart datapath.  When the src2 value for row A is zero, row C is boosted to the first cycle.  Similarly, when the src2 value for row B is zero, row D is boosted to the first cycle.  If all non-zero src2 values are able to complete in a single cycle, the second cycle is skipped altogether.  The table below shows what happens in all possible combinations of the four src2 operands being zero.

**Table 15: 16x2x2 datapath utilization when sparsity is present**
| **Row A src2 zero** | **Row B src2 zero** | **Row C src2 Zero** | **Row D src2 zero** | **Cycle 1 main dpath** | **Cycle 1 wart dpath** | **Cycle 2 main dpath** | **Cycle 2 wart dpath** |
| --- | --- | --- | --- | --- | --- | --- | --- |
| No | No | No | No | A | B | C | D |
| No | No | No | Yes | A | B | C | None |
| No | No | Yes | No | A | B | None | D |
| No | No | Yes | Yes | A | B | SKIPPED | SKIPPED |
| No | Yes | No | Yes | A | D | C | None |
| No | Yes | No | Yes | A | None | C | None |
| No | Yes | Yes | No | A | D | None | None |
| No | Yes | Yes | Yes | A | None | SKIPPED | SKIPPED |
| Yes | No | No | No | C | B | None | D |
| Yes | No | No | Yes | C | B | SKIPPED | SKIPPED |
| Yes | No | Yes | No | None | B | None | D |
| Yes | No | Yes | Yes | None | B | SKIPPED | SKIPPED |
| Yes | Yes | No | Yes | C | D | SKIPPED | SKIPPED |
| Yes | Yes | No | Yes | C | None | SKIPPED | SKIPPED |
| Yes | Yes | Yes | No | None | D | SKIPPED | SKIPPED |
| Yes | Yes | Yes | Yes | None or early-term | None or early-term | SKIPPED | SKIPPED |

In all three modes, in the case where all src2 values are zero and the hardware can detect it sufficiently soon, and there are no DSRs which are modified by the instruction, the instruction will be terminated early and will not waste time sending null operations down the pipeline.  The only thing which may require DSR modification is the save\_address bit being set (this would be required for a src1 FIFO DSR, for example).  This optimization does not apply to FMAC48H since advancing down the pipeline has the side effect of updating the codebook index.

For these sparsity optimizations to take effect, the hardware must be able to determine sufficiently early that the src2 operands are zero.  See section 31.2 for more information.

# New wavelet triggered task capabilities

Heisenberg expands the number of formats available for wavelet-triggered tasks.  Additionally, the old 32-bit sparse format is deprecated in favor of a more bandwidth efficient format.  The extra width of the new 64-bit registers are used in many cases, often redundantly with the 16-bit registers.  As a general rule, a packed version of the WTT data is available in R0 and unpacked data in R1-R3.   In many cases, R0-R1 and R2-R3 are duplicates.

The WTT task type is configured in the input queue configuration registers.

## Restrictions on mixing data with wavelet triggered tasks

Some of the new WTT formats are variable size, with the size dependent on the sparsity of the operation.  With efficient packing of data on the fabric, the complete set of data needed to start a task will not always arrive in a single cycle from the fabric.  In fact, some of the formats can’t possibly arrive in a single cycle because up to 5 half-wavelets can be required.  As data is moved from the fabric to the input queues, the hardware keeps track of how many additional half-wavelets are needed from the fabric before a new task can be started.  In order for this tracking to work correctly, it is generally required that **only **wavelet-triggered task data is present in the color’s data stream when variable-sized WTT modes are enabled.  In these configurations, it is generally not allowed to intermix other data with the wavelet triggered tasks (e.g. mixing data that is consumed by fabric vectors for DMA) because if it were, the hardware would be unable to know at the time the data is moved into the input queue how it will be used.  Additionally, it is required that the input queue must be empty before changing its configuration to enable a variable-sized wavelet triggered task.

Similar rules apply to **all** WTT formats when using range filters.  The range filters need to be able to determine which words are index words to correctly apply the filter, and it determines this based on the data format for the queue.  If there is data intermingled with wavelet-triggered-tasks, the filters will be unable to distinguish the two types of data and may get out of sync.

The rules can be ignored if it is guaranteed that any intermingled data is blocks of the same length as wavelet-triggered tasks and is consumed in units that match the wavelet-triggered task format.  This may be fairly straightforward for fixed-size formats, but probably very difficult to do with variable-sized formats.  Also be aware that range filters would still be applied to this intermingled data.

## Wavelet triggered task formats

### 16-bit wavelet triggered task

This is the simplest format and is backward compatible with Schrodinger’s half-wavelet triggered task mode.

**Table 16: 16-bit wavelet triggered task**
| **Sequence** | **Use** | **GPR** |
| --- | --- | --- |
| 0 | Data | R0\[15:0\], R1\[15:0\], R2\[15:0\], R3\[15:0\], and R4\[15:0\] |

The upper bits of R0-R4 are filled with zero. 

### 32-bit wavelet triggered task

This format is the default format and is backwards compatible with prior architectures. This format can be used for 16-bit dense data (2 wavelets at a time), 8-bit sparse data with full-sized index, 16-bit sparse data, or 32-bit dense data.  It is also used for control-wavelet triggered tasks.  It consists of two half-wavelets:

**Table 16: 32-bit wavelet triggered task**
| **Sequence** | **Use** | **GPR** |
| --- | --- | --- |
| 0 | Data. | R0\[15:0\], R2\[15:0\] |
| 1 | Index (sparse) or data (dense) | R1\[15:0\], R3\[15:0\], R4\[15:0\], R0\[31:16\], and R2\[31:16\] |

The upper bits of R0-R4 are filled with zero .

### 32-bit sparse wavelet triggered task

This format is intended for 32-bit sparse wavelet-triggered tasks.  It differs from Feynman and  Schrodinger in that only 48 bits are required.  The SDR/FYN format uses a sequence of data0/index/data1/index where the two index values are required to be the same.

**Table 16: 32-bit sparse wavelet triggered task**
| **Sequence** | **Use** | **GPR** |
| --- | --- | --- |
| 0 | Index | R4\[15:0\] |
| 1 | Data | R0\[15:0\] and R2\[15:0\] |
| 2 | Data | R1\[15:0\], R3\[15:0\], R0\[31:16\], and r2\[31:16\] |

The upper bits of R0-R4 are filled with zero.

### 16-bit 2x sparse wavelet triggered task.

This format is intended for using 16x2x1 sparse mode calculations.  If either of Data0 or Data1 is zero, they can be omitted and the corresponding bit in the index cleared to indicate it is not present.  When a task is triggered, the implicit zero will be filled into the appropriate GPRs.  If both mask bits are zero, there are still 2 half-wavelets sent, but the second is ignored.  It is generally expected that software will avoid sending anything at all if both data words are zero.

**Table 16: 16-bit 2x sparse wavelet triggered task**
<table>
  <thead>
    <tr>
      <th><strong>Sequence</strong></th>
      <th><strong>Use</strong></th>
      <th><strong>GPR</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>0</td>
      <td>Index<br>Bits 15:2 loaded to R4[14:1].  Bits 0 and 15 of R4 are forced to zero.<br>Bits 1:0 Bit mask of valid data to follow</td>
      <td>R4[15:0]</td>
    </tr>
    <tr>
      <td>1</td>
      <td>Data0  (present only if bit 0 of sequence 0 is 1.)</td>
      <td>R0[15:0], R2[15:0]</td>
    </tr>
    <tr>
      <td>1 or 2</td>
      <td>Data1  (present only if bit 1 of sequence 0 is 1.)</td>
      <td>R1[15:0], R3[15:0], R0[31:16] and R2[31:16]</td>
    </tr>
    <tr>
      <td>1</td>
      <td>Unused filler sent only if mask[1:0] is zero.</td>
      <td>N/A</td>
    </tr>
  </tbody>
</table>

The upper bits of R0-R4 are filled with zero.

### 16-bit 4x sparse wavelet triggered task.

This format is intended for using 16x2x2 or 8x4x1 sparse mode calculations.  If any of Data0/1/2/3 is zero, they can be omitted and the corresponding bit in the index cleared to indicate it is not present.  When a task is triggered, the implicit zero will be filled into the appropriate GPRs.  If all four mask bits are zero, there are still 2 half-wavelets sent, but the second is ignored.  It is generally expected that software will avoid sending anything at all if all data words are zero.

**Table 16: 16-bit 4x sparse wavelet triggered task**
<table>
  <thead>
    <tr>
      <th><strong>Sequence</strong></th>
      <th><strong>Use</strong></th>
      <th><strong>GPR</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>0</td>
      <td>Index<br>Bit 15:4 loaded to R4[14:3].  Bit 15 and bits [2:0] of R4 are forced to 0<br>Bits 3:0 Bit mask of valid data to follow</td>
      <td>R4</td>
    </tr>
    <tr>
      <td>1</td>
      <td>Data0 (present only if bit 0 of sequence 0 is 1.)</td>
      <td>R0[15:0]</td>
    </tr>
    <tr>
      <td>1 or 2</td>
      <td>Data1 (present only if bit 1 of sequence 0 is 1.)</td>
      <td>R1[15:0] and R0[31:16]</td>
    </tr>
    <tr>
      <td>1, 2, or 3</td>
      <td>Data2 (present only if bit 2 of sequence 0 is 1.)</td>
      <td>R2[15:0] and R0[47:32]</td>
    </tr>
    <tr>
      <td>1, 2, 3, or 4</td>
      <td>Data3 (present only if bit 3 of sequence 0 is 1.)</td>
      <td>R3[15:0] and R0[63:48] and R2[31:16]</td>
    </tr>
    <tr>
      <td>1</td>
      <td>Unused filler sent only if mask[3:0] is zero.</td>
      <td>N/A</td>
    </tr>
  </tbody>
</table>

Registers are filled as shown in the table below, according to the bit mask in the four lsbs of sequence 0.  Those registers corresponding to a zero mask bit will be loaded with zero.

**Table 16: 8-bit sparse 4x WTT register loads**
<table>
  <thead>
    <tr>
      <th><strong>Bit mask</strong></th>
      <th><strong>R</strong><strong>0</strong><strong>[15:0]</strong></th>
      <th><strong>R</strong><strong>0</strong><strong>[31:16]</strong><br><strong>R</strong><strong>1</strong><strong>[15:0]</strong></th>
      <th><strong>R</strong><strong>0</strong><strong>[47:38]</strong><br><strong>R</strong><strong>2</strong><strong>[15:0]</strong></th>
      <th><strong>R</strong><strong>0</strong><strong>[63:48]</strong><br><strong>R</strong><strong>3</strong><strong>[15:0]</strong><br><strong>R</strong><strong>2</strong><strong>[31:16]</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>0000</td>
      <td>0</td>
      <td>0</td>
      <td>0</td>
      <td>0</td>
    </tr>
    <tr>
      <td>0001</td>
      <td>Seq1</td>
      <td>0</td>
      <td>0</td>
      <td>0</td>
    </tr>
    <tr>
      <td>0010</td>
      <td>0</td>
      <td>Seq1</td>
      <td>0</td>
      <td>0</td>
    </tr>
    <tr>
      <td>0011</td>
      <td>Seq1</td>
      <td>Seq2</td>
      <td>0</td>
      <td>0</td>
    </tr>
    <tr>
      <td>0100</td>
      <td>0</td>
      <td>0</td>
      <td>Seq1</td>
      <td>0</td>
    </tr>
    <tr>
      <td>0101</td>
      <td>Seq1</td>
      <td>0</td>
      <td>Seq1</td>
      <td>0</td>
    </tr>
    <tr>
      <td>0110</td>
      <td>0</td>
      <td>Seq1</td>
      <td>Seq2</td>
      <td>0</td>
    </tr>
    <tr>
      <td>0111</td>
      <td>Seq1</td>
      <td>Seq2</td>
      <td>Seq3</td>
      <td>0</td>
    </tr>
    <tr>
      <td>1000</td>
      <td>0</td>
      <td>0</td>
      <td>0</td>
      <td>Seq1</td>
    </tr>
    <tr>
      <td>1001</td>
      <td>Seq1</td>
      <td>0</td>
      <td>0</td>
      <td>0</td>
    </tr>
    <tr>
      <td>1010</td>
      <td>0</td>
      <td>Seq1</td>
      <td>0</td>
      <td>Seq2</td>
    </tr>
    <tr>
      <td>1011</td>
      <td>Seq1</td>
      <td>Seq2</td>
      <td>0</td>
      <td>Seq3</td>
    </tr>
    <tr>
      <td>1100</td>
      <td>0</td>
      <td>0</td>
      <td>Seq1</td>
      <td>Seq2</td>
    </tr>
    <tr>
      <td>1101</td>
      <td>Seq1</td>
      <td>0</td>
      <td>Seq2</td>
      <td>Seq3</td>
    </tr>
    <tr>
      <td>1110</td>
      <td>0</td>
      <td>Seq1</td>
      <td>Seq2</td>
      <td>Seq3</td>
    </tr>
    <tr>
      <td>1111</td>
      <td>Seq1</td>
      <td>Seq2</td>
      <td>Seq3</td>
      <td>Seq4</td>
    </tr>
  </tbody>
</table>

### 16-bit 4x dense wavelet triggered task.

This format is intended for use with 16x2x2 or 8x4x1 dense mode calculations.  It can also be used for 64-bit dense mode calculations or 2x32-bit dense mode.

**Table 16: 16-bit 4x dense wavelet triggered task**
| **Sequence** | **Use** | **GPR** |
| --- | --- | --- |
| 0 | Data0 | R0\[15:0\] |
| 1 | Data1 | R1\[15:0\] and R0\[31:16\] |
| 2 | Data2 | R2\[15:0\] and R0\[47:32\] |
| 3 | Data3 | R3\[15:0\] and R0\[63:48\] and R2\[31:16\] |

R4 will be set to zero on task start.

### 8-bit 1x sparse

This format uses a single quarter wavelet for both data and index; it is intended for sparse-mode FP8.  The index range is limited in this format; if a larger index required, the 8-bit 2x sparse wavelet-triggered task format should be used instead.

**Table 16: 8-bit 1x wavelet triggered task**
<table>
  <thead>
    <tr>
      <th><strong>Sequence</strong></th>
      <th><strong>Use</strong></th>
      <th><strong>GPR</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>0</td>
      <td>Bits 7:0 – Data<br>Bits 15:8 – Index 11:4</td>
      <td>R0[7:0], R2[7:0]<br>R4[11:4]</td>
    </tr>
  </tbody>
</table>

All of R1 and R3 and register bits of R2 and R4 not shown in the table above are filled with zero.

### 8-bit 2x sparse wavelet triggered task

This format is intended for use with 16x2x1 sparse mode FP8 calculations.  This is always a 32-bit format, but differs from the other 32-bit format in the way GPRs are loaded.

**Table 16: 8-bit 2x sparse wavelet triggered task**
<table>
  <thead>
    <tr>
      <th><strong>Sequence</strong></th>
      <th><strong>Use</strong></th>
      <th><strong>GPR</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>0</td>
      <td>Index</td>
      <td>R4[15:0]</td>
    </tr>
    <tr>
      <td>1</td>
      <td>Bits 7:0 – Data 0<br>Bits 15:8 – Data 1</td>
      <td>R0[7:0], R2[7:0]<br>R1[7:0], R3[7:0], R0[15:8], and R2[15:8]</td>
    </tr>
  </tbody>
</table>

The upper bits of R2, R3, and R4 are filled with zero.

### 8-bit 4x sparse wavelet triggered task

This format is intended for use with 16x2x2 or 8x4x1 sparse mode FP8 calculations.  The four lsbs of the index are used as a bitmask to indicate which of the four data to follow are valid.  These four data must be packed as indicated by the bitmask. The wavelet at sequence 2 is not present if two or fewer data are valid.  Sequence 1 is not present if the bitmask is zero. If all four mask bits are zero, there are still 2 half-wavelets sent, but the second is ignored.  It is generally expected that software will avoid sending anything at all if all data words are zero.

**Table 16: 8-bit 4x sparse wavelet triggered task**
<table>
  <thead>
    <tr>
      <th><strong>Sequence</strong></th>
      <th><strong>Use</strong></th>
      <th><strong>GPR</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>0</td>
      <td>Index<br>Bit 15:4 loaded to R4[14:3].  Bit 15 and bits [2:0] of R4 are forced to 0<br>Bits 3:0 Bit mask of valid data to follow.</td>
      <td>R4[15:0]</td>
    </tr>
    <tr>
      <td>1</td>
      <td>Bits 7:0 – First data<br>Bits 15:8 – Second data</td>
      <td>See below</td>
    </tr>
    <tr>
      <td>2</td>
      <td>Bits 7:0 – Third data<br>Bits 15:8 – Fourth data</td>
      <td>See below</td>
    </tr>
    <tr>
      <td>1</td>
      <td>Unused filler sent only if mask[1:0] is zero.</td>
      <td>N/A</td>
    </tr>
  </tbody>
</table>

Registers are filled as shown in the table below, according to the bit mask in the four lsbs of sequence 0.  The upper bits of registers R0-R3 not specified in the table are always loaded with zero.  Bits 63:16 of R4 is always set to zero.

**Table 16: 8-bit sparse 4x WTT register loads**
<table>
  <thead>
    <tr>
      <th><strong>Bit mask</strong></th>
      <th><strong>R</strong><strong>0</strong><strong>[7:0]</strong></th>
      <th><strong>R</strong><strong>1</strong><strong>[7:0]</strong><br><strong>R</strong><strong>0</strong><strong>[</strong><strong>15:8</strong><strong>]</strong></th>
      <th><strong>R</strong><strong>2</strong><strong>[7:0]</strong><br><strong>R</strong><strong>0</strong><strong>[</strong><strong>23:16</strong><strong>]</strong></th>
      <th><strong>R</strong><strong>3</strong><strong>[7:0]</strong><br><strong>R</strong><strong>0</strong><strong>[</strong><strong>31:24</strong><strong>]</strong><br><strong>R</strong><strong>2</strong><strong>[</strong><strong>15:8</strong><strong>]</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>0000</td>
      <td>0</td>
      <td>0</td>
      <td>0</td>
      <td>0</td>
    </tr>
    <tr>
      <td>0001</td>
      <td>Seq1[7:0]</td>
      <td>0</td>
      <td>0</td>
      <td>0</td>
    </tr>
    <tr>
      <td>0010</td>
      <td>0</td>
      <td>Seq1[7:0]</td>
      <td>0</td>
      <td>0</td>
    </tr>
    <tr>
      <td>0011</td>
      <td>Seq1[7:0]</td>
      <td>Seq1[15:8]</td>
      <td>0</td>
      <td>0</td>
    </tr>
    <tr>
      <td>0100</td>
      <td>0</td>
      <td>0</td>
      <td>Seq1[7:0]</td>
      <td>0</td>
    </tr>
    <tr>
      <td>0101</td>
      <td>Seq1[7:0]</td>
      <td>0</td>
      <td>Seq1[15:8]</td>
      <td>0</td>
    </tr>
    <tr>
      <td>0110</td>
      <td>0</td>
      <td>Seq1[7:0]</td>
      <td>Seq1[15:8]</td>
      <td>0</td>
    </tr>
    <tr>
      <td>0111</td>
      <td>Seq1[7:0]</td>
      <td>Seq1[15:8]</td>
      <td>Seq2[7:0]</td>
      <td>0</td>
    </tr>
    <tr>
      <td>1000</td>
      <td>0</td>
      <td>0</td>
      <td>0</td>
      <td>Seq1[7:0]</td>
    </tr>
    <tr>
      <td>1001</td>
      <td>Seq1[7:0]</td>
      <td>0</td>
      <td>0</td>
      <td>Seq1[15:8]</td>
    </tr>
    <tr>
      <td>1010</td>
      <td>0</td>
      <td>Seq1[7:0]</td>
      <td>0</td>
      <td>Seq1[15:8]</td>
    </tr>
    <tr>
      <td>1011</td>
      <td>Seq1[7:0]</td>
      <td>Seq1[15:8]</td>
      <td>0</td>
      <td>Seq2[7:0]</td>
    </tr>
    <tr>
      <td>1100</td>
      <td>0</td>
      <td>0</td>
      <td>Seq1[7:0]</td>
      <td>Seq1[15:8]</td>
    </tr>
    <tr>
      <td>1101</td>
      <td>Seq1[7:0]</td>
      <td>0</td>
      <td>Seq1[15:8]</td>
      <td>Seq2[7:0]</td>
    </tr>
    <tr>
      <td>1110</td>
      <td>0</td>
      <td>Seq1[7:0]</td>
      <td>Seq1[15:8]</td>
      <td>Seq2[7:0]</td>
    </tr>
    <tr>
      <td>1111</td>
      <td>Seq1[7:0]</td>
      <td>Seq1[15:8]</td>
      <td>Seq2[7:0]</td>
      <td>Seq2[15:8]</td>
    </tr>
  </tbody>
</table>

### 8-bit 4x dense wavelet triggered task

This format is intended for use with 16x2x2 or 8x4x1 dense mode FP8 calculations.  

**Table 16: 8-bit 4x dense wavelet triggered task**
<table>
  <thead>
    <tr>
      <th><strong>Sequence</strong></th>
      <th><strong>Use</strong></th>
      <th><strong>GPR</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>0</td>
      <td>Bits 7:0 – First data<br>Bits 15:8 – Second data</td>
      <td>R0[7:0]<br>R1[7:0], R0[15:8]</td>
    </tr>
    <tr>
      <td>1</td>
      <td>Bits 7:0 – Third data<br>Bits 15:8 – Fourth data</td>
      <td>R2[7:0], R0[23:16]<br>R3[7:0], R0[31:24], R2[15:8]</td>
    </tr>
  </tbody>
</table>

The upper bits of r0-r3 not shown in the table above are always set to zero. R4 is set to zero.

### 8-bit 2x dense wavelet triggered task

This format is intended for use with 16x2x1 dense mode FP8 calculations.  

**Table 16: 8-bit 2x dense wavelet triggered task**
<table>
  <thead>
    <tr>
      <th><strong>Sequence</strong></th>
      <th><strong>Use</strong></th>
      <th><strong>GPR</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>0</td>
      <td>Bits 7:0 – First data<br>Bits 15:8 – Second data</td>
      <td>R0[7:0], R2[7:0]<br>R1[7:0], R3[7:0], R0[15:8], and R2[15:8]</td>
    </tr>
  </tbody>
</table>

The upper bits of R0-R3 not shown in the table above are always set to zero.  R4 is set to zero.

### 64-bit sparse wavelet triggered task.

This format is intended for use with FP64 sparse mode calculations

**Table 16: 64-bit sparse wavelet triggered task**
| **Sequence** | **Use** | **GPR** |
| --- | --- | --- |
| 0 | Index | R4\[15:0\] |
| 1 | Data0 | R0\[15:0\] |
| 2 | Data1 | R1\[15:0\] and R0\[31:16\] |
| 3 | Data2 | R2\[15:0\] and R0\[47:32\] |
| 4 | Data3 | R3\[15:0\] and R0\[63:48\] and R2\[31:16\] |

The upper bits of R0-R4 not shown in the table above are always set to zero.

## Value of R5 loaded on wavelet triggered tasks

The R5 value loaded at the start of wavelet triggered tasks is extended to include a task ID field.  For control tasks, this will be the 6-bit task ID from the wavelet.  If the input queue has an alternate data task ID defined, then for non-control tasks, this will be the task ID from the input queue register modified as defined in section 18.2 for task rotation or task customization where appropriate.  Otherwise, If the alternate task of a task rotator is selected, it will be zero.  If an alternate task customization task is selected when the input queue does not have an alternate task ID defined, it will be the 3-bit ID of the alternate task zero-extended to 6 bits.  Otherwise, it is simply a copy of the queue ID zero-extended to 6 bits.

**Table 16: R5 value loaded by wavelet triggered task**
| **Bits** | **Value** |
| --- | --- |
| 12:7 | Task ID.  If bit 5 is set, then this will be the task ID from the control wavelet.  If bit 6 is set, this will be the alternate task ID.  Otherwise, this will be a copy of the input queue id. |
| 6 | Task is an alternate task, either from task rotation or task customization, or because the input queue is configured to use an alternate task id. |
| 5 | Task started by control wavelet |
| 4:3 | Always zero |
| 2:0 | Input queue ID |

# Fabric changes

## 64-bit fabric

The tile-to-tile fabric will be increased from 32-bits per cycle to 64-bits per cycle, doubling the bandwidth of the fabric.  

In order to keep terminology consistent across generations, data will be carried in 64-bit double-wavelets consisting of up to four 16-bit half wavelets.  A “wavelet” is still 32-bits, but that size no longer has much physical meaning.  Anywhere from one to four half wavelets can be valid in a given cycle.  In order to get the best possible fabric utilization, software may need to take steps to reduce underutilized cycles.

From software’s standpoint, all data on the fabric consists of a series of half wavelets.   These can be pushed into the fabric in units of any size supported by the hardware.  The hardware will pack data as tightly as possible to avoid unused space.  When there are not sufficient half wavelets to fill 64 bits, the hardware can be programmed to wait either for a specified amount of time, or indefinitely, for sufficient data to be available.

Control messages are always 32-bit and are always transferred on the fabric by themselves; the extra 32 bits are unused when transferring control wavelets.  The format of control wavelets is unchanged from Schrodinger. 

## Support for legacy mode dropped

Schrodinger supported a legacy mode intended to ease backward compatibility with Feynman.  Heisenberg drops support for legacy mode.  As a reminder, legacy mode on Schrodinger behaves as follows:

- Input side:
  - Any 16-bit half-wavelet received on the fabric is padded with 16 bits of zero before pushing to the input queue.
  - Any instruction consuming an odd number of 16-bit half-wavelets in a cycle (by executing with an odd SIMD width) pops one extra half-wavelet from the input queue and discards it.
- Output side:
  - Any instruction which generates an odd number of 16-bit half-wavelets in a cycle adds an extra 16 bits of padding when pushing to the output queue.

The above features are **removed** on Heisenberg.  All input and output queues will always run in dense mode.

## Local switch advance replaced with sideband advance/reset

On prior generations, there is a feature which allows the local fabric switch to be advanced at the end of a vector.  The fabric local switch advance function was restricted for use on colors configured with input switches, but not with output switches. The switch flip was constrained to the sending tile.

On Heisenberg, local switch flip feature is replaced with “sideband advance.”  Similar to local-switch advance on prior generations, a fabric output DSR can be configured to send a “sideband-advance-at-end” which will attach a sideband-advance marker to the last word of the vector.  This will cause the local router’s switch to advance.  Unlike the old local-switch-advance, the sideband-advance is carried through the fabric queues and is thus allowed to be used with any type of switch configuration, including output switches.  Additionally, the sideband advance can be propagated through the fabric from tile to tile, following these rules:

- A per-color configuration bit is added which enables sideband advance propagation.  If not enabled, the sideband advance is always “popped” before transmission to the next tile (this makes it backwards compatible with local-switch-advance).  Otherwise, the sideband advance signal is popped (removed) according to the color’s pop mode which would be used for “advance” commands in a control wavelet.
- Tiles which receive a sideband advance on the fabric from a neighboring tile will advance their fabric switches the same as if a control wavelet with an “advance” command at the head of its command queue arrived.

An analogous sideband-reset mechanism is also added to Heisenberg.  Fabric output DSRs can be configured to send a sideband reset at the end of a vector.  As with the sideband advance, the sideband reset is attached to the last data item.  Instead of a switch advance, it behaves as if a switch reset had been received.  If advance-on-reset is configured in the current switch state, the sideband reset will behave like an advance instead.   If a wavelet has both a sideband advance and sideband reset, the sideband advance takes precedence.  Sideband reset is propagated through the fabric according to the following rules:

- If the wavelet also has a sideband advance, sideband reset is always propagated, even when the sideband advance is popped (i.e. sideband advance is the 1st command on the command queue and sideband reset is the 2nd command on the queue).
- Otherwise, the sideband reset is popped under the same conditions that a head-of-queue reset command would be popped from a control wavelet.
- Tiles which receive a sideband reset without a sideband advance on the fabric from a neighboring tile will reset (or advance in advance-on-reset mode) their fabric switches the same as if a control wavelet with a “reset” command at the head of its queue had arrived.

Sideband advance and sideband reset are primarily intended to be used only with data wavelets.  However, for backwards compatibility with local switching, they may be used with control wavelets provided the following criteria are met:

- The command at the head of the control wavelet command queue must be a NOP whenever a sideband reset or sideband advance is attached.  This rule applies not only when sent from the CE to the fabric, but when sent between tiles.  It also applies even to enhanced-mode control wavelets where the TTL is non-zero.
- Control wavelet command popping is performed independently from sideband command popping.  This means that a color in unconditional pop mode will pop both the sideband command “queue” and the control wavelet command queue.

## Per-color priority

Heisenberg adds a per-color priority configuration register.  Each color can be either in high or low priority mode.  This is used for arbitration for the North/South/East/West fabric ports.  The offramp fabric port arbitration algorithm is governed by the priority assigned in the input queue configuration register (this is unchanged from Schrodinger.)

In order to prevent starvation, the fabric can be provisioned with a poor-man’s weighted-fair mechanism.  A 5-bit field in the fabric miscellaneous configuration register sets the maximum number of consecutive cycles where high-priority wavelets will be given precedence over lower priority.  Once that number of cycles has elapsed with an outstanding low-priority request but no low-priority progress, low priority wavelets will be guaranteed a slot.  This applies to the North/South/East/West ports but not to the offramp port.

## Fabric configuration register changes

The fabric misc. config register is modified as follows.  Changes in green.

**Table 17: Fabric misc. config register format**
<table>
  <thead>
    <tr>
      <th>15</th>
      <th>Fabric Transmit disable.  When set, fabric transmission in all four directions is disabled, except for configuration wavelets.  The offramp is NOT disabled. This configuration bit was in the PCR on Schrodinger.</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>14</td>
      <td>Fabric receive disable.  When set, fabric receive is disabled, except for configuration wavelets, in all four directions.  The onramp is NOT disabled.  The fabric is in a stall state; no data will be lost. This configuration bit was in the PCR on Schrodinger.</td>
    </tr>
    <tr>
      <td>13</td>
      <td>Disable transmission of hardware-based messages for configuring self-stall and message passing.</td>
    </tr>
    <tr>
      <td>12</td>
      <td>Disable hardware-based message passing configuration for tiles in feedthrough mode.  Normally, in feedthrough mode, message-passing enable/disable is derived from neighbor tiles.  If this bit is set, the normal configuration register is used even in feedthrough mode.</td>
    </tr>
    <tr>
      <td>11</td>
      <td>Disable hardware-based mechanism for enable/disable self-stalls.  Self-stall enable-disable is controlled by bit 0 in switch configuration 2 if the hardware mechanism is disabled</td>
    </tr>
    <tr>
      <td>10:6</td>
      <td>Maximum cycles to wait before forcing selection of a low-priority wavelet.  If this register is set to zero, there is no maximum.</td>
    </tr>
    <tr>
      <td>5</td>
      <td>Never disable switch wavelet self-stall logic <br>Fabric onramp disable.  This configuration bit was in the PCR on Schrodinger.</td>
    </tr>
    <tr>
      <td>3</td>
      <td>Message passing bank 1 enable (new message passing config register used instead)</td>
    </tr>
    <tr>
      <td>2</td>
      <td>Message passing bank 0 enable (new message passing config register used instead)</td>
    </tr>
    <tr>
      <td>4:1</td>
      <td>Feedthrough Mode.   On Schrodinger, there was a single configuration bit, and the feedthrough direction was always N/S or E/W.  On Heisenberg, feedthrough mode may turn corners, and the path must be explicitly specified.<br> If set to a non-zero value, feedthrough mode is enabled.  This is a 4-bit mask of ports which are used.  If non-zero, there <strong>must</strong> be exactly 2 bits set.<br>Bit 4 - enable North port<br>Bit 3 – enable South port<br>Bit 2 – enable East port<br>Bit 1 – enable West port</td>
    </tr>
    <tr>
      <td>0</td>
      <td>Teardown disable </td>
    </tr>
  </tbody>
</table>

The per-color switch-config 2 register is modified as follows.  Highlighted in yellow are pre-existing fields which exist even on non-switching colors.   Highlighted in green are new fields which exist even on non-switching colors.  In green text are fields which are new and exist only on switching colors.

**Table 17 Switch configuration register 2**
<table>
  <thead>
    <tr>
      <th>15:7</th>
      <th>Reserved</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>6</td>
      <td>Disable self-stall advertised to neighbors.  The state of this bit is sent to the tile’s neighbors.  It should be set to 1 if no input switches are configured on the color.  Set to 0 otherwise.  Note that the advertisement happens only when a write happens to any color’s Basic fabric configuration register.<br>Note that colors with no switching logic will always advertise self-stall disable.</td>
    </tr>
    <tr>
      <td>5</td>
      <td>Disable setting of teardown in progress when teardowns are received.</td>
    </tr>
    <tr>
      <td>4</td>
      <td>High priority mode</td>
    </tr>
    <tr>
      <td>3</td>
      <td>Sideband advance is non-local.  When set to 0, sideband advance is unconditionally popped before sending any wavelet to the fabric, regardless of where the wavelet originated.  On non-switching colors, this bit is always 1 (sideband advance is passed through unchanged, regardless of where it originated.)</td>
    </tr>
    <tr>
      <td>2</td>
      <td>Ignore no-CE bit in control wavelets. </td>
    </tr>
    <tr>
      <td>1</td>
      <td>Force pending wavelet to redirect to CE.  (For debug dump of fabric state.  See section <strong>Error! Reference source not found.</strong>)  Write-only.</td>
    </tr>
    <tr>
      <td>0</td>
      <td>Disable self-stall, except for teardowns. New to Heisenberg: This is applied only if hardware-based color 25 control of self-stalls is disabled in the fabric misc config register.</td>
    </tr>
  </tbody>
</table>

## Fabric latency improvements

Normally, the minimum fabric latency is two cycles.  Under limited conditions, some wavelets can be forwarded with one cycle latency.  The conditions are:

- Output direction must be opposite of the input direction (East to West, North to South, etc.)
- Colors with message passing enabled are not eligible for 1-cycle latency.
- Wavelets which swap colors are not eligible for 1-cycle latency.
- Control wavelets are not eligible for 1-cycle latency unless the color is in no-pop mode.
- Colors using the fabric adder are not eligible.

Note that in the case where a wavelet is multicast to more than one fabric destination, it is possible for a 1-cycle latency wavelet to exit the fabric before, or at the same time as, the previous wavelet of the same color leaves the other fabric port(s).  Wavelets will, of course, always remain in order from the perspective of any given output port.

## Switch self-stall

See the Schrodinger PRM for a more detailed discussion of switch self-stall.

On Heisenberg, the self-stall requirement is reduced from three cycles to two cycles.

Heisenberg also changes the mechanism used to enable and disable self-stall.  On Schrodinger, the self-stall can be disabled by configuration of the transmitting tile.  This makes programming difficult since each tile must know how its neighbor is configured.  Additionally, skip-tiles (used in certain repair scenarios) and fab\_terms are not normally visible to high-level software, making them difficult or impossible to program.

On Heisenberg, a per-color self-stall enable/disable is maintained in the **receiving **tile.  The state of this configuration bit is advertised to its neighbors.  Generally, software can disable self-stalls on a color if there are no input switches configured on the color, but should be enabled if there are any switching colors.

The state of the self-stall disable configuration registers is sent to the neighbors using an automatic hardware mechanism.  This mechanism is triggered by a write to any color’s configuration register 0.  Generally, the self-stall disable should be set first as part of color configuration, and then configuration register is written to clear teardown-in-progress.  The neighbor tiles will be notified of any change in self-stall configuration changes at that time.

## Message passing

The 64-bit fabric necessitates changes to the message-passing architecture.  It is very similar to message-passing on Schrodinger, with the following differences:

- The basic message size quantum is four half-wavelets instead of two.  Bits 4:0 of the message header is interpreted as number of double-wavelets, minus 1, in the message.  The header is included in this count, so a value of 0 in bits 4:0 means a 32-bit header followed by 32-bits of data.
- When sending messages, the output queue should be configured to always pack into 64-bit wavelets; sending fewer than four half-wavelets per cycles is not allowed, except for the end-of-message (see below for more information).  This can be done by programming the output queue’s partial wavelet delay to “delay forever”.
- When not using the message size in the header, or if terminating a message early, a sideband-advance should be sent.  On Schrodinger, control wavelets were used.  It is illegal to send control wavelets in message passing mode on Heisenberg.
- A message can be ended at any time by sending a sideband advance, including on boundaries that are not multiples of four half-wavelets, except that the minimum message size is 32 bits.
- If the final double wavelet is not a multiple of 64 bits, it is padded with zeros before being sent to the input queue of the receiver; the receiver will always see messages which are a multiple of 4 half-wavelets.
- The first half-wavelet of the last double-wavelet of the message will be marked with a “ctrl” bit in the input queue.  If using term-on-ctrl to stop reading a message from the input queue, there will always be four more half-wavelets to be read out to complete the message.
- If using wavelet-triggered tasks to read messages, the input queue’s “no control task” configuration bit can be set to avoid triggering control tasks on single double-wavelet messages.
- If using wavelet-triggered tasks to read messages, variable sized WTT formats are not allowed.
- Task customization mode should not be used on an input queue which is receiving messages.
- Filters may be used with message passing mode.  However, the filter will **not** see the end-of-message control bit which is written to the input queue.

Heisenberg allows a subset of the five colors in a block to be enabled for message passing mode when it is known that they will not all be used.  For example, if message passing is being used only to send messages from East to West and it is guaranteed by construction that no other directions are needed, only the colors used by the CE and East inputs need to be enabled.  The simplest algorithm for determining which colors to enable is to treat the entire region of tiles enabled for message passing the same and enable colors on all tiles in the region as follows:

- The CE color is always enabled.
- If any message can flow from an originator to its destination which is anywhere to the E, NE, or SE, the west side input color should be enabled.
- If any message can flow from an originator to its destination which is anywhere to the W, NW, or SW, the east side input color should be enabled.
- If any message can flow from an originator to its destination which is anywhere to the N, NW, or NE, the south side input color should be enabled.
- If any message can flow from an originator to its destination which is anywhere to the S, SW, or SE, the north side input color should be enabled.

A more complex algorithm can be used if, for example, it is known that certain message paths can never be used.  In this case, the following algorithm can be used per-tile:

- If the tile can receive messages or send messages, the CE color must be enabled.
- If any immediately adjacent tile N, S, E, or W, can send a message which transits this tile, the CE color must be enabled.
- If a message can enter from the east, the east side input must be enabled.
- If a message can originate from or transit through the tile immediately to the SE or NE and enter this tile, the east side input must be enabled.
- If a message can enter from the west, the west side input color must be enabled.
- If a message can originate from or transit through the tile immediately to the SW or NW and enter this tile, the west side input must be enabled.
- If a message can enter from the north, the north side input color must be enabled.
- If a message can enter from the south, the south side input color must be enabled.
- If a message can exit to the north, the south side input must be enabled.
- If a message can exit to the south, the north side input must be enabled.
- If a message can exit to the east, the west side input must be enabled.
- If a message can exit to the west, the east side input must be enabled.

The configuration bits to enable message passing have been removed from the fabric misc. config register. Instead, a new message passing configuration register is used, as shown below.

**Table 17 : Message passing configuration register**
| 15:10 | Reserved |
| --- | --- |
| 9 | Bank 1 CE color message passing enable |
| 8 | Bank 1 North input color message passing enable |
| 7 | Bank 1 South input color message passing enable |
| 6 | Bank 1 East input color message passing enable |
| 5 | Bank 1 West input color message passing enable |
| 4 | Bank 0 CE color message passing enable |
| 3 | Bank 0 North input color message passing enable |
| 2 | Bank 0 South input color message passing enable |
| 1 | Bank 0 East input color message passing enable |
| 0 | Bank 0 West input color message passing enable |

Additionally, the requirements for configuring message passing have changed relative to Schrodinger as follows:

- The input direction for message passing colors should be set to 5 (disabled).  On Schrodinger, they must be set to the direction the color is supposed to receive from.
- E/W and N/S color swap fields should be set to 0 (no swap).  On Schrodinger, they must be set to 7 (special value for message passing.)

When feedthrough mode is on (for skip tiles), message passing configuration, is, by default, taken from neighbor tiles.  The changes to input mask and swap configuration make the fabric configuration compatible with the default configuration for skip tiles.

## Teardown pending

The mechanism for activating task 29 when a teardown is processed by the fabric has been changed as follows:

- The color’s teardown pending register is set unconditionally when a teardown wavelet is popped from the fabric.  On Schrodinger, it is set only if the wavelet does not go to the CE.
- There is a per-color T29 disable register which defines which colors cause a task 29 Activation.
- A new task-29 join function is added.  This allows an arbitrary set of fabric queues and input queues to be specified in a mask register.  When the teardown-pending bits of all fabric colors in the mask are set, and all input queues which are enabled in the mask are empty, task 29 is triggered.
- The teardown pending register has been changed from clear-on-read to write-1-to-clear.

The teardown pending register is modified as follows:

**Table 17: Teardown pending register**
| 31 | Join function task 29 activation pending.  This bit is write-1-to-clear.  It is also reset by soft\_reset. |
| --- | --- |
| 30:24 | Reserved |
| 23:0 | Teardown pending for fabric colors.  These bits are write-1-to-clear.  They are also reset by soft reset. |

### Teardown task 29 join function

An arbitrary set of fabric colors and input queues can be selected with a mask register to define a condition to activate task t29.  The fabric color conditions are satisfied when the corresponding teardown pending bits in the teardown pending register are set.  The input queue condition is satisfied when the input queues corresponding to the input queue mask bits are set.  The hardware will guarantee that when a teardown is popped from the fabric queue and pushed to an input queue, the input queue will not register as “empty” in the window between fabric queue pop and input queue push.

The new Task 29 disable register is as follows:

**Table 17: Task 29 disable register**
| 31 | Disable join function Task 29 activation. |
| --- | --- |
| 30:24 | Reserved |
| 23:0 | Disable task 29 activation for fabric colors. |

The new Join function mask register is as follows:

**Table 17: Task 29 Join mask**
| 31:24 | Require input queues to be empty for join function to activate task 29.  Set register bits to 1 to include input queues in the join function. |
| --- | --- |
| 23:0 | Require color queue teardown pending bits to be set for the join function to activate task 29. |

When the join function activates task 29, it will set bit 31 of the teardown pending register.  It will not activate task 29 again until bit 31 of the teardown pending register is cleared.  It also will not activate task 29 if disabled by bit 31 of the task 29 disable register.

To avoid false triggers from the join function, the recommended programming rules are:

- At initialization time, make sure that either the join mask is pre-programmed as desired or that task-29 activation by the join function is disabled before releasing the tile’s soft reset.  Activation of task 29 by the join function is disabled while soft reset is asserted.
- Reprogram the join mask only when task-29 join activations are disabled either by bit 31 of the teardown pending register bit or by bit 31 of the task 29 disable register.  Make sure to clear any previously set teardown-pending bits that the new join function is dependent on before re-enabling the join function.

## All colors support switching

On Schrodinger only 16 of the 24 colors supported fabric switching.  On Heisenberg, all 24 colors support switching.  It is not allowed to enable switching on a color which also has the fabric adder enabled.

# Input queue modifications

## Capacity doubled

All input queues are doubled in size relative to Schrodinger

Queue 0:  8 double-wavelets; can be doubled to 16 when queue 1 is disabled.

Queue 1:  8 double-wavelets

Queue 2:  4 double-wavelets; can be doubled to 8 when queue 3 is disabled.

Queue 3:  4 double-wavelets

Queue 4:  4 double-wavelets; can be doubled to 8 when queue 5 is disabled.

Queue 5:  4 double-wavelets

Queue 6:  4 double-wavelets; can be doubled to 8 when queue 7 is disabled.

Queue 7:  4 double-wavelets

## Alternate data task ID selection

A 6-bit alternate data task ID has been added to the per-queue configuration registers. 

When the alternate task ID is non-zero and both task customization and task rotation are disabled on the input queue, it is used as the task ID to start execution when a wavelet triggered task is started by a data (i.e. non-control) wavelet.   This task ID is used to compute an address for start of execution as if a starting a control wavelet triggered task for the same ID.  i.e. any start-IP offsets configured for control wavelet entrypoints are applied when calculating the entrypoint.

If task customization is enabled, a non-zero value in any of the 6 bits of the alternate task ID enables adjustment of the task IDs used to start execution.  However, only the three msbs are used as the adjustment.  The three lsbs come from the task customization logic.  The data task is also relocated in this case, using 0b000 as the three lsbs of the task ID.

If using rotating tasks without task customization, a non-zero value relocates both the primary and alternate data task ID.  The 5 msbs of the register are used to choose the task ID.  For normal tasks the lsb will be set to 1. For tasks activated when the counter wraps around, the lsb will be set to 0.  e.g. setting the alternate task ID to 2 or 3 will use alternate task 3 most of the time and alternate task 2 when the counter wraps around.

## Slave mode deprecated

Heisenberg does not support slave mode input queues.  If data replication is needed, it must be done in the fabric, for example by using the color swap configuration to replicate the data on arrival into two different color queues.

## Configuration changes

The input queue configuration registers have been expanded to four registers per queue.  For each queue, the four registers are contiguous in the address map, allowing them to be accessed in a burst.  The first three registers are shown below.  Deletions compared to Schrodinger are marked in red; additions in green.  The fourth register is currently unused and is not shown.

**Table 18: Input queue configuration register 0**
<table>
  <thead>
    <tr>
      <th>15</th>
      <th>Task customization enable.</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>14</td>
      <td>Enable task rotation. If enabled in conjunction with Task Customization, this enables accumulator rollup using the task-rotator’s limit as the period between rollups.</td>
    </tr>
    <tr>
      <td>13</td>
      <td>Task rotator select (see section <strong>Error! Reference source not found.</strong> of Schrodinger PRM)</td>
    </tr>
    <tr>
      <td>12</td>
      <td>Half-wavelet triggered task enable.  Now configured with WTT type</td>
    </tr>
    <tr>
      <td>11</td>
      <td>Filter enabled – this bit must be set if any filters are enabled for the color assigned to this queue.  Doing so will add one additional cycle of latency to the time it takes to move a wavelet from the fabric to the CE.  Failure to set this bit when filtering is enabled will result in undefined behavior. It is ok to set this bit when there is not a filter enabled, but doing so may result in a slight performance loss.<br>Deprecated on Heisenberg.  It is no longer necessary to set this bit when enabling filters.</td>
    </tr>
    <tr>
      <td>10</td>
      <td>Control wavelet at head of makes queue ready for task pick even if number wavelets to start task is not satisfied.  Setting this bit also disables no-pop mode when a control wavelet is at the head of the queue. This mode will have no effect if control tasks are disabled (in configuration register 2) </td>
    </tr>
    <tr>
      <td>9</td>
      <td>Priority used to arbitrate for offramp<br>0 = Low priority<br>1 = High priority</td>
    </tr>
    <tr>
      <td>8</td>
      <td>No pop mode.  In this mode, no wavelets are popped off the queue on task start.  The data from the first wavelet(s) is still written to the GPRs.  Tasks started by control wavelets when bit 10 is also set will ignore this bit.  No-pop mode may not be used on queues where task customization is enabled.</td>
    </tr>
    <tr>
      <td>7</td>
      <td>Slave mode enable.  Slave mode is deprecated.</td>
    </tr>
    <tr>
      <td>6</td>
      <td>Master enable</td>
    </tr>
    <tr>
      <td>5</td>
      <td>Dense mode Deprecated.  Dense mode is always enabled.</td>
    </tr>
    <tr>
      <td>4:0</td>
      <td>Color</td>
    </tr>
  </tbody>
</table>

**Table 18: Input queue configuration register 1**
<table>
  <thead>
    <tr>
      <th>15</th>
      <th> Self-block on task start.  When set, starting a task from this queue will cause the queue’s color to be blocked.  The block happens with the same timing as if a BLK instruction were executed as the first instruction of the task.  If there is a simultaneous unblock instruction or DSR unblock side effect for the task color at start of task, the unblock will take precedence over the auto-block.</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>14</td>
      <td>prefetch mode, bit 2, for data-wavelet triggered tasks of this color.<br>Disable icache writes.  The icache is always read, even if this bit is set.</td>
    </tr>
    <tr>
      <td>13</td>
      <td>Prefetch mode, bit 1, for data-wavelet triggered tasks of this color.<br>Prefetch timid mode.  When set, a request for main memory prefetch will be delayed until cache hit/miss is determined.  This will result in lower prefetch performance, but reduced power, possibly resulting in less throttling.</td>
    </tr>
    <tr>
      <td>12</td>
      <td>Prefetch mode, bit 0, for data-wavelet trigger tasks of this color.<br>Aggressive prefetch mode.  When set, a new sequential prefetch request is made as long as prefetch buffers are available.  When clear, a sequential prefetch request is only made when the prior request has completed, and it is known that a new request is required.</td>
    </tr>
    <tr>
      <td>11:9</td>
      <td>Control task entrypoint offset (See section <strong>Error! Reference source not found.</strong>)</td>
    </tr>
    <tr>
      <td>8:4</td>
      <td>Number of half wavelets required to start a task, minus 1.<br>00000 = ½ wavelet<br>00001 = 1 wavelet (two half-wavelets)<br>00010 = 1 ½ wavelets (three half-wavelets)<br>00011 = 2 wavelets (four half wavelets)<br>00100 = 2 ½ wavelets (five half wavelets)<br>00101 = 3 wavelets (six half wavelets)<br>00110 = 3 ½ wavelets (seven half wavelets)<br>00111 = 4 wavelets (eight half wavelets)<br>…<br>11111 = 16 wavelets (32 half wavelets)<br>When using one of the fixed-size wavelet-triggered task formats, this minimum allowable value of this field is the number of haf-wavelets in the WTT format, minus 1.  When using one of the variable-sized sparse wavelet triggered task formats, this field is ignored; the hardware will ensure there is always enough half-wavelets to start a new task in this case.</td>
    </tr>
    <tr>
      <td>3</td>
      <td>Double size mode (even-numbered queues only)</td>
    </tr>
    <tr>
      <td>2</td>
      <td>32-bit sparse mode Old 32-bit sparse format is deprecated.  New 32-bit sparse format is selected with the new WTT task mode.</td>
    </tr>
    <tr>
      <td>1:0</td>
      <td>Prng id for tasks picked from this queue</td>
    </tr>
  </tbody>
</table>

**Table 18: Input queue configuration register 2**
<table>
  <thead>
    <tr>
      <th>15:11</th>
      <th>Reserved</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>10</td>
      <td>Control task disable.  When set, all wavelet triggered tasks started will be the data task, even with a control wavelet at head of queue.</td>
    </tr>
    <tr>
      <td>9:4</td>
      <td>Alternate data task ID.  See Section 18.2.</td>
    </tr>
    <tr>
      <td>3:0</td>
      <td>Wavelet triggered task type<br>0: Legacy 32-bit<br>1: 16-bit<br>2: 8-bit x1 sparse<br>3: 8-bit x2 sparse<br>4: 8-bit x2 dense<br>5: 8-bit x4 dense<br>6: 16-bit x4 dense<br>7: 32-bit sparse<br>8: 64-bit sparse<br>9-11: Reserved<br>12: 8-bit x4 sparse<br>13: 16-bit x2 sparse<br>14: 16-bit x4 sparse<br>15: Reserved</td>
    </tr>
  </tbody>
</table>

# CE output queue modifications.

## Queue sizes

The CE output queue sizes have been doubled relative to Schrodinger.  The queue size configuration register behaves the same was as on Schrodinger, but relative sizes are 2x.

**Table 19: Output queue size configuration register**
| 15:6 | Reserved |
| --- | --- |
| 5:4 | Queue 6/7 size config |
| 3:2 | Queue 3/4/5 size config |
| 1:0 | Queue 0/1/2 size config |

**Table 19: Output Queue 0/1/2 size encoding (units of 16-bit half-wavelets)**
| Queue 0/1/2 size config | Queue 0 size | Queue 1 size | Queue 2 size |
| --- | --- | --- | --- |
| 00 | 32 | 32 | 32 |
| 01 | 64 | 0 | 32 |
| 10 | 48 | 0 | 48 |
| 11 | 32 | 16 | 48 |

**Table 19: Output Queue 3/4/5 size encoding (units of 16-bit half-wavelets)**
| Queue 3/4/5 size config | Queue 3 size | Queue 4 size | Queue 5 size |
| --- | --- | --- | --- |
| 00 | 32 | 32 | 32 |
| 01 | 64 | 0 | 32 |
| 10 | 48 | 0 | 48 |
| 11 | 32 | 16 | 48 |

**Table 19: Output Queue 6/7 size encoding (units of 16-bit half-wavelets)**
| Queue 6/7 size config | Queue 6 size | Queue 7 size |
| --- | --- | --- |
| 00 | 32 | 32 |
| 01 | 64 | 0 |
| 10 | 48 | 16 |
| 11 | Undefined | Undefined |

## Configuration register change

The per-queue output queue configuration register has been modified as follows:

**Table 19: Output queue configuration register format**
<table>
  <thead>
    <tr>
      <th>15</th>
      <th>Reserved</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>14</td>
      <td>Disable transmission of odd numbers of half-wavelets.</td>
    </tr>
    <tr>
      <td>13</td>
      <td>Enable color change control wavelets.</td>
    </tr>
    <tr>
      <td>12:10</td>
      <td>Half-wavelet Partial quad-data-wavelet delay<br>0 = Disabled<br>1 = 16 cycles<br>2 = 32 cycles<br>3 = 48 cycles<br>4 = 64 cycles<br>5 = 128 cycles<br>6 = 256 cycles<br>7 = delay forever</td>
    </tr>
    <tr>
      <td>9</td>
      <td>Dense mode Deprecated.  Queues are always dense mode in Heisenberg.</td>
    </tr>
    <tr>
      <td>8:4</td>
      <td>Color</td>
    </tr>
    <tr>
      <td>3:0</td>
      <td>Rate limit</td>
    </tr>
  </tbody>
</table>

Dense mode configuration has been deprecated.  Queues are always in dense mode on Heisenberg.

Bit 14 enables a mode which will disable transmission of odd numbers of half-wavelets on the fabric.  When enabled, only groups of two or four half-wavelets will be sent.   This mode will be ignored and odd-sized wavelet packings will be sent without padding in the following situations (these are the same as the ones which will cause the “delay forever on partial-quad-data-wavelet” mode to be ignored) :

- A control wavelet starts with an odd number of half-wavelets remaining to be sent before it.
- A fabric vector with a flush-on-end is sent and ends on an odd boundary.
- An oqflush instruction is used to flush the queue and there are an odd number of half-wavelets.
- Transmit state machine forces an odd-sized transmission.
- The half-wavelet at the head of queue has sideband advance or sideband reset associated with it.

The half-wavelet delay mode has been modified to delay transmission of anything that is not either a full 64-bit wavelet or a control wavelet.  When enabled in conjunction with the mode which disable odd-sized half wavelets, the timer will start countdown once at least 2 half-wavelets are ready to send; it will NOT start if there is a single half-wavelet.

## Control wavelet injection

The output queues can be configured to convert sideband-advance or sideband-reset into full control wavelets.  Each queue has a configuration register which can be used to enable control wavelet injection for sideband-advance, sideband-reset, or both.   When enabled, any data in the output queue marked with an advance/reset which is to be converted will be sent **without** the advance/reset.  A following control wavelet is then injected into the data stream.  The control wavelet is one of 8 pre-configured control wavelets.  The 8 preconfigured wavelets are in registers and a 3-bit select is in the per-queue control-injection configuration registers.

The per-queue control injection configuration registers look like this:

**Table 19: Output queue control inject configuration registers**
| 15:9 | Reserved |
| --- | --- |
| 8 | Enhanced mode.  Should be set to 1 if the color the queue is transmitting on is using enhanced-mode control wavelets |
| 7:5 | Table Index for sideband-reset converted control wavelets |
| 4 | Enable sideband reset control conversion |
| 3:1 | Table Index for sideband-advance converted control wavelets |
| 0 | Enable sideband advance control conversion |

The control wavelet table is defined by a table of 16-bit values.  For standard format control wavelets, 6 bits are used for the task ID and 9 bits are used to define the first three switching commands.  The third command is repeated for the remaining 5 commands in the control wavelet.  In Enhanced mode, one full command+TTL can be encoded and a second command with TTL=0 or 1 can be encoded.  The remaining two commands are NOP+TTL=0.  The eight wavelet table registers look like this:

**Table 19: Injected control wavelet table**
<table>
  <thead>
    <tr>
      <th></th>
      <th><strong>Standard mode</strong></th>
      <th><strong>Enhanced Mode</strong></th>
      <th><strong>Color change</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>15</td>
      <td>Reserved</td>
      <td>Reserved</td>
      <td>Reserved</td>
    </tr>
    <tr>
      <td>14:12</td>
      <td>Command 2 (and cmd 3-7)</td>
      <td>Command 1 + one bit of TTL</td>
      <td>Reserved</td>
    </tr>
    <tr>
      <td></td>
      <td></td>
      <td></td>
      <td>Reserved</td>
    </tr>
    <tr>
      <td>11</td>
      <td rowspan="2">Command 1</td>
      <td rowspan="3">Command 0 + 4-bit TTL</td>
      <td>Reserved</td>
    </tr>
    <tr>
      <td>10:9</td>
      <td rowspan="2">New Color</td>
    </tr>
    <tr>
      <td>8:6</td>
      <td>Command 0</td>
    </tr>
    <tr>
      <td>5</td>
      <td rowspan="2">Task ID</td>
      <td>No CE</td>
      <td rowspan="2">0x3f</td>
    </tr>
    <tr>
      <td>4:0</td>
      <td>Task ID</td>
    </tr>
  </tbody>
</table>

The encoded control wavelets look like this:

**Table 19: Injected control wavelet**
<table>
  <thead>
    <tr>
      <th></th>
      <th><strong>Standard mode</strong></th>
      <th><strong>Enhanced Mode</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>31:30</td>
      <td>0</td>
      <td>0</td>
    </tr>
    <tr>
      <td>29:28</td>
      <td>Command 2[1:0]</td>
      <td>0 (command 2 NOP)</td>
    </tr>
    <tr>
      <td>27:25</td>
      <td>Command 1</td>
      <td>Command 1 plus command 1 TTL[0]</td>
    </tr>
    <tr>
      <td>24:22</td>
      <td>Command 0</td>
      <td>Command 0 plus bit 0 of command 0 TTL.</td>
    </tr>
    <tr>
      <td>21</td>
      <td rowspan="2">Task ID</td>
      <td>No CE</td>
    </tr>
    <tr>
      <td>20:16</td>
      <td>Task ID</td>
    </tr>
    <tr>
      <td>15:13</td>
      <td>Command 2</td>
      <td>0 (command 3 TTL[3:1] = 0)</td>
    </tr>
    <tr>
      <td>12:10</td>
      <td>Command 2</td>
      <td>0 (command2 TTL[3:1] = 0)</td>
    </tr>
    <tr>
      <td>9:7</td>
      <td>Command 2</td>
      <td>0 (cmd 1 TTL[3:1] = 0)</td>
    </tr>
    <tr>
      <td>6:4</td>
      <td>Command 2</td>
      <td>Command 0 TTL[3:1]</td>
    </tr>
    <tr>
      <td>3:1</td>
      <td>Command 2</td>
      <td>0 (command 3 NOP, TTL[0] = 0)</td>
    </tr>
    <tr>
      <td>0</td>
      <td>Command 2, bit 2 </td>
      <td>0 (command 2 TTL[0] = 0)</td>
    </tr>
  </tbody>
</table>

When data has both a sideband advance and sideband reset and only one of the two is converted, the unconverted sideband signal is sent out normally with the original data and the converted control wavelet follows.

When data has both a sideband advance and sideband reset and both are converted, the original data is sent with no sideband signals.  The injected control wavelet corresponding to the sideband advance is sent first and then the control wavelet corresponding to the sideband reset.

An injected control wavelet can also be used to perform a color change on the output queue.  In this case, the register format for both standard and enhanced mode is the same.  The per-queue color-change-enable bit must be set in the per-queue configuration register to use this feature.  If it is not set, a control wavelet will be injected as it normally would.  A color change is indicated by setting bits 5:0 of the control wavelet register to 0x3f and the new color in bits 10:6.  In this case, no control wavelet is sent on the fabric.  The output queue’s color field is changed to the new color and all subsequent wavelets destined for the output queue go to the new color.

## Update to color-change wavelet behavior

Schrodinger’s color-change wavelet behavior has a fatal flaw in that color-change wavelets cannot be popped and processed unless the fabric can accept wavelets of the old color.  This means that a change in fabric input switch position away from the CE or the fabric being in teardown will prevent the color change from taking effect.

Heisenberg modifies the behavior of the output queues to detect color-change wavelets at the head of an output queue and will allow them to be popped and processed.  Similarly, when using control wavelet injection, an injected color-change at the head of the queue will be allowed to take place even if the queue is otherwise blocked by the fabric.

## Status register changes

While the format of the status registers stay the same, the “queue\_empty” status register bits have modified behavior.  They will not show empty unless both the output queue is empty and there are no pending control-convert wavelets to be sent.  Additionally, if the queue is in-use as a data queue of a transmit state machine in one of the sparse modes, any data pending in the transmit state machine must be completely consumed before the queue is considered empty.

## Oqflush changes

The oqflush mechanism remains the same, but what is considered an “empty” queue changes slightly.  In order to be considered empty, the queue itself must be empty and there may not be any pending control-convert wavelets to be sent.  Additionally, if the queue is in-use as a data queue of a transmit state machine in one of the sparse modes, any data pending in the transmit state machine must be completely consumed before the queue is considered empty.

# Dense to Sparse translation

Heisenberg provides three hardware-accelerated alternatives for dense to sparse translation.

## No transmit state machine.

There are a set of eight new SMERGE instructions, one for each sparse mode supported by Heisenberg.  These instructions take two source operands.  One operand is the data portion of a data group and the other is the index.  The SMERGE instructions format the data according to the sparse mode selected.  Any zero data, defined as floating point +/-0.0, is suppressed.  When a data grouping is all zero, nothing is sent.  These instructions push a variable amount of data onto the output queues and can only have a fabric destination; they may not write to memory.

When used in conjunction with a DSR which attaches sideband advance/reset to the end of sequence, and the last SIMD grouping of the sequence is all dropped because of zero data, these instructions will manufacture a control wavelet which has all commands set to NOP/no-CE and task ID 32 (this encoding is selected to work in both enhanced mode and normal mode).  This wavelet is pushed to the output queue and is used to transport the sideband advance/reset through the fabric.  Note that if the output queues are programmed to convert sideband-advance/reset to control wavelets, the manufactured wavelet is still sent even if there are no sideband signals left after control conversion.

## Software indexed transmit state machine.

This is similar to the above and uses the same instructions.  However the instruction behavior is modified so that if a data grouping would normally be dropped, a single half wavelet is always pushed on the output queue.  Each data grouping is marked with meta data to indicate the length of the grouping.

The transmit state machine, described in the next section, is used to send a sequence of data groupings and control wavelets.  The extra half-wavelet pushed to the output queue for dropped groupings is needed by the transmit state machine to correctly adjust its counter.  The state machine will drop the marker half-wavelets, however, and repack the data for optimal transmission.

Because of the extra bandwidth used for dropped data groups and the longer latency needed for repacking, this mechanism is slightly less efficient than not using the state machine.  The only reason to use this mechanism is if the arbitrary sequencing of data groups and control wavelets provides an advantage.

## Hardware indexed transmit state machine.

There are a set of eight new SENCD instructions, one for each sparse mode.  These instructions take a single operand which is the data portion of the data grouping.  The SENCD instructions compress out zero values and encode sufficient metadata to allow the transmit state machine to finish final encoding of the data groups and then push the compressed data to the output queue.  When a data group is all zero, a single 16-bit half-wavelet marker is pushed to the output queue so the state machine knows to count it and adjust its index.

As with the software-indexed mode, the transmit state machine, described in the next section, is used to send a sequence of data groupings and control wavelets.  In this case, however, the transmit state machine inserts the index values and finalizes encoding of the sparse data group.  Any all-zero data groups are dropped.

This is the most efficient of the three mechanisms.  The SENCD instructions can run at twice the SIMD width of the SMERGE instructions and the output queues are used more efficiently.  The only conditions where this mode are likely to be difficult to use are if the pattern of index values cannot easily be described by a simple strided access pattern.

# Transmit state machine

In order to accommodate the new sparse wavelet formats and 64-bit fabric, the Heisenberg transmit state machine’s sparse modes are substantially different from Schrodinger’s.  The dense modes work substantially the same, though differ in detail.  The number of state machines has been reduced from three on Schrodinger to two on Heisenberg.

## General concept

There are two transmit state machines.  Each state machine is associated with two queues, one for data, and one for control.  The control queue holds commands for the state machine and control wavelets.  The data queue holds data.  In general, a state machine starts operation by popping a 32-bit command from its control queue.  The command formats vary according to mode, and are described in more detail below.  However, in general, the command consists of a sequence of “send \<X\> data values” then “send \<Y\> control wavelets” where X and Y are part of the command word.  The data comes from the data queue and any control wavelets come from the control queue.  Once a command is exhausted, a new command is popped and the sequence continues.

## State machine configuration

Each state machine has a configuration register as defined below.

**Table 21: Transmit state machine configuration register**
<table>
  <thead>
    <tr>
      <th>15:9</th>
      <th>Reserved</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>8:6</td>
      <td>Partial word delay.  Meaningful only in sparse modes.  Defines the amount of time to wait before sending a partial wavelet.  This is ignored at the end of a data sequence.<br>0 = Disabled<br>1 = 16 cycles<br>2 = 32 cycles<br>3 = 48 cycles<br>4 = 64 cycles<br>5 = 128 cycles<br>6 = 256 cycles<br>7 = delay forever</td>
    </tr>
    <tr>
      <td>5</td>
      <td>Queue select.<br>For state machine 0, 0 means ctrl queue 1, data queue 2; 1 means ctrl queue 7, data queue 0<br>For state machine 1, 0 means ctrl queue 4, data queue 5; 1 means ctrl queue 6, data queue 3</td>
    </tr>
    <tr>
      <td>4:0</td>
      <td>State machine mode:<br>0: Disabled<br>0x8: Dense 16-bit<br>0x9: Dense 32-bit (Can also be used for Dense software indexed 16x1; use the MERGE instruction.)<br>0xa: Dense 64-bit<br>0x10: Sparse, hardware indexed 16x1 (Can also be used for Dense hardware indexed 16x1)<br>0x11: Sparse, hardware indexed 16x2<br>0x12: Sparse, hardware indexed 16x4<br>0x13: Sparse, hardware indexed 32x1 (Can also be used for Dense hardware indexed 32x1)<br>0x14: Sparse, hardware indexed 8x1<br>0x15: Sparse, hardware indexed 8x2<br>0x16: Sparse, hardware indexed 8x4<br>0x17: Sparse, hardware indexed 64x1 (Can also be used for Dense hardware indexed 64x1)<br>0x18: Sparse, software indexed 16x1<br>0x19: Sparse, software indexed 16x2<br>0x1a: Sparse, software indexed 16x4<br>0x1b: Sparse, software indexed 32x1 (Can also be used for Dense software indexed 32x1)<br>0x1c: Sparse, software indexed 8x1<br>0x1d: Sparse, software indexed 8x2<br>0x1e: Sparse, software indexed 8x4<br>0x1f: Sparse, software indexed 64x1 (Can also be used for Dense software indexed 64x1)</td>
    </tr>
  </tbody>
</table>

The control queue for the state machine must be configured as follows:

- Control wavelet injection must be disabled.
- No odd half wavelets must be enabled
- Partial word delay should be set to “none”
- Rate limiting may be enabled as desired.  This will rate limit pops from the control queue.
- Color change may be enabled as desired.

The data queue for the state machine must be configured as follows:

- Control wavelet injection must be disabled.
- In dense 64-bit mode, partial word delay must be configured to “forever”; no odd half-wavelets can be any value
- In dense 32-bit mode, no odd half-wavelets must be enabled.  Partial word delay may be configured as desired.  The state machine will override any partial word delay when at the end of a data phase with an odd number of 32-bit words.
- In  dense 16-bit mode, Partial word delay and no-odd-half wavelets may be configured as desired.  The state machine will override both of these if necessary at the end of a data phase.
- In sparse modes, both partial word delay and no odd half-wavelets must be disabled.  (The state machine’s partial-word delay feature can instead be used.).
- Rate limiting may be enabled as desired.  This will rate limit pops from the data queue.
- Color change should be disabled.

## Sending data to the state machines

The command queues are always popped in increments of 2 words, but can be written using any sized operand from any instruction except for the SENCD AND SMERGE instructions.  Any setting of the ctrl bit pushed to the queue is ignored.  Control wavelets popped from the control queue are always sent with the control bit set even if they were pushed to the queue without it set.  Sideband advance/reset should not be pushed to the control queue.

In dense mode, the data queues can be written by any instructions except for the SENCD/SMERGE instructions.  It is not allowed to set the control bit, sideband advance, or sideband reset on any data pushed into a transmit state machine data queue.

Except for the cases described in the next paragraph, in hardware-indexed sparse mode, the SENCD instruction matching the mode of the state machine **must **be used to push data to the data queue.  It is not allowed for the instruction’s destination DSR to set the ctrl, sideband advance, or sideband reset bits.

Hardware indexed mode for 16x1, 32x1, and 64x1 can also be used to send dense data with the state machine adding an index.  In this case, the SENCD/SMERGE instructions are not used.  Instead any other instruction with a 16-, 32-, or 64-bit destination can be used to write the data queue in 16x1 mode.  Any other instruction with a 32- or 64-bit destination can be used in 32x1 mode, and any other instruction with a 64-bit destination can be used in 64x1 mode.  These instructions may not set ctrl, sideband\_advance, or sideband reset.

In software-indexed sparse mode, the SMERGE or DMERGE (32x1, 64x1 only) instruction matching the mode of the state machine **must** be used to push data to the data queue.  It is not allowed for the instruction’s destination DSR to set the ctrl, sideband advance, or sideband reset bits.

## Dense mode

When operating in dense mode, the command word format always looks like this:

**Table 21: Dense mode TXSM command format**
| 31:29 | Control sequence 1  control wavelet count |
| --- | --- |
| 28 | Data sequence 1 send sideband reset with last data |
| 27 | Data sequence 1 send sideband advance with last wavelet |
| 26:16 | Data sequence 1 data group count  |
| 15:13 | Control sequence 0  control wavelet count |
| 12 | Data sequence 0 send sideband reset with last data |
| 11 | Data sequence 0 send sideband advance with last wavelet |
| 10:0 | Data sequence 0 data group count  |

After popping the command word, the state machine proceeds as follows:

- If “Data sequence 0 data group count” is non-zero, send that many data groups from the data queue.  The definition of “data group” depends on the mode.  In 16-bit mode, the count is the number of 16-bit words to send; in 32-bit mode, it is the number of 32-bit words to send; in 64-bit mode, it is the number of 64-bit words to send.
- The last data word can be optionally tagged with sideband-advance and/or sideband reset.  If “Data sequence 0 data group count” is zero, the “Data sequence 0 sideband advance” and “Data sequence 0 sideband reset” bits are ignored.
- If “Control sequence 0 control wavelet count” is non-zero, send that many control wavelets from the control queue.
- Repeat the same process for Data sequence 1 and Control sequence 1.
- Pop a new command word from the control queue, and repeat.

Any or all of the counts can be set to zero without restriction.  

## Software-indexed sparse mode

In software-indexed sparse mode, the SMERGE or DMERGE (32x1 or 64x1 only) instruction appropriate to the mode is used to merge an index stream and a data stream.  The instruction will examine the data, and, in the case of SMERGE, if it is a floating point zero (all zeros in the case of the x4 and x2 modes), will push a single half-wavelet marker onto the output queue.  Otherwise, it constructs the proper wavelet sequence for the mode, compressing out any zeros (SMERGE only) where appropriate.  The wavelet sequence is then pushed onto the output queue.  The bits in the output queue normally used for ctrl, sideband-advance, and sideband-reset are repurposed to encode a count of valid half wavelets which is sent with the first word of each sequence.  The count is set to zero for sequences which should not be sent because the data is all-zero.

The state machine command word format is identical to the format used in dense mode.  The count value in the “data count” fields is the number of sparse data groups to send.  In most cases, a “data group” is defined by what is pushed by executing a single SMERGE\*/DMERGE\* operation.  The exception is SMERGE8x1 which pushes two data groups, one for each of the pair of 8-bit operands. The state machine counts down once for each data group, including dropped groups.  Dropped half-wavelet markers inserted by SMERGE\* are removed from the sequence of data sent to the fabric.

When the command is configured to send a sideband advance/reset at the end of a data sequence, the state machine will attempt to tack it onto the last word of data sent.  Because there may be drops at the end of the sequence (or the entire sequence may be dropped!), it is possible that the final words of a sequence are sent before the state machine knows that they are the final words.  In that case, a special control wavelet will be manufactured.  This control wavelet has all NOP+no CE commands, task ID 32.  (On enhanced mode colors, this is a no-CE wavelet with all four commands set to NOP+TTL=9).  The control wavelet will not be observed by any CE, but will carry the sideband advance/sideband reset bits that should have gone out with the final data words.

Because the state machine may be continually discarding variable amounts of data and then repacking what is left, the data queue’s mechanisms for eliminating or limiting partial wavelet transmission should not be used.  Instead, the state machine configuration register provides its own equivalent mechanism to limit partial wavelet transmission.  The state machine will always override partial wavelet limits at the end of a data sequence.

## Hardware indexed sparse mode

In hardware-indexed sparse mode, the SENCD instruction appropriate to the mode is used to pack only the data portion of the wavelet into the output queues.  The ctrl/sideband-advance/sideband reset bits in the output queue are used to carry metadata to tell the transmit state machine about each data group.  Details vary by mode and can be found on the SENCD instruction pages, though these details would only be externally visible when looking at a debug dump of the output queues.  As with the SMERGE instructions, there is always a single marker half-wavelet sent for each dropped data group so that the state machine can properly count data groups.

In hardware indexed mode, the state machine provides the index stream.  This requires both a starting index for each data sequence and a stride which is applied for each data group in the sequence.  A “set stride” command must be issued before any other command when the state machine starts up.  It looks like this:

**Table 21: Set Stride command format**
| 31 | Command format.  Must be 1.   |
| --- | --- |
| 30:16 | Reserved |
| 15:0 | Stride |

Failure to set a stride will result in undefined behavior.

Once the stride has been set, data count, control count and index are set with commands that look like this:

**Table 21: Hardware indexed TXSM command format**
| 31 | Command format.  Must be 0 |
| --- | --- |
| 30:16 | Starting index |
| 15:13 | control wavelet count |
| 12 | send sideband reset with last data |
| 11 | send sideband advance with last wavelet |
| 10:0 | data count |

The lower 16 bits  of the command are identical to the format used for dense mode and software indexed mode.  The index is 15 bits.  Usage and restrictions on stride and index are described in the table below.

**Table 21: Hardware indexed index and stride usage**
<table>
  <thead>
    <tr>
      <th><strong>Mode</strong></th>
      <th><strong>Index encoding</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>16x1</td>
      <td>Index is placed in lower 16 bits of index field.  Bit 15 of index half-wavelet is always 0.<br>Stride 14:0 is added to the index at the end of each data group.</td>
    </tr>
    <tr>
      <td>16x2</td>
      <td>Index is shifted left by 1.  Bits 14:1 of the index are placed in bits 15:2 of the index half-wavelet.  Bits 1:0 of the index half wavelet are used to indicate data valid bits; these come from the metadata pushed on the output queue by the SENCD instructions.<br>Stride 15:1 is added to the 15-bit index at the end of each half wavelet.<br>It is required that index bit 0 is always 0 and stride bits 1:0 are always zero.  Failure to follow these restrictions will result in a corrupted data stream.</td>
    </tr>
    <tr>
      <td>16x4</td>
      <td>Index is shifted left by 1.  Bits 14:3 of the index are placed in bits 15:4 of the index half-wavelet.  Bits 3:0 of the index half wavelet are used to indicate data valid bits; these come from the metadata pushed on the output queue by the SENCD instructions.<br>Stride 15:1 is added to the 15-bit index at the end of each half wavelet.<br>It is required that index bits 2:0 are always 0 and stride bits 3:0 are always zero.  Failure to follow these restrictions will result in a corrupted data stream.</td>
    </tr>
    <tr>
      <td>32x1</td>
      <td>Same as 16x1</td>
    </tr>
    <tr>
      <td>8x1</td>
      <td>Index is shifted left by 1.  Bits 14:7 of the index are placed in bits 15:8 of the half-wavelet.  Bits 7:0 of the half wavelet are data.<br>Stride 15:1 is added to the 15-bit index at the end of each half wavelet.<br>It is required that index bits 6:0 are always 0 and stride bits 7:0 are always zero.  Failure to follow these restrictions will result in a corrupted data stream.</td>
    </tr>
    <tr>
      <td>8x2</td>
      <td>Same as 16x1</td>
    </tr>
    <tr>
      <td>8x4</td>
      <td>Same as 16x4</td>
    </tr>
    <tr>
      <td>64x1</td>
      <td>Same as 16x1</td>
    </tr>
  </tbody>
</table>

As with software indexed mode, the state machine may inject a special control wavelet for sideband advance/reset in cases where the final words of a sequence are sent before the state machine knows they are final.

Also similar to software indexed mode, the data queue controls should not be used for partial wavelet limitation; the state machine controls must be used instead.

## Hardware indexed dense mode

Hardware indexed mode for 16x1, 32x1, and 64x1 can also be used to send dense data with the state machine adding an index.  In this case, the SENCD/SMERGE instructions are not used.  Instead any other instruction with a 16-, 32-, or 64-bit destination can be used to write the data queue in 16x1 mode.  Any other instruction with a 32- or 64-bit destination can be used in 32x1 mode, and any other instruction with a 64-bit destination can be used in 64x1 mode.  These instructions may not set ctrl, sideband advance, or sideband reset.

In this case, the state machine is configured for sparse hardware-indexed mode 16x1/32x1/64x1 mode. Since the SENCD instructions are not used, all data is passed through, even if it is zero.

## Color change

Any control wavelet sent from the state machine’s transmit queue can be a color change wavelet.  The control queue’s color-change-enable configuration bit must be set.  If color change is enabled, any control wavelet popped from the queue which has task ID set to 0x3f will cause a color change on both the data and control queues to the color specified in bits 26:24 of the control wavelet; the color change wavelet will not be sent on the fabric.

In cases where either the state machine is waiting for a valid command or is in the state to pop a control wavelet from the control queue with a color change at the head of the output queue, the pop will be allowed to take place even if the fabric color is stalled.

## Dynamic reconfiguration of transmit state machines.

When enabling a transmit state machine using CE microcode, it should be ensured that the output queues to be used by the state machine are empty, for example by using the oqflush mechanism.  The output queues and state machine configuration registers should all be written, and then there should be at least 3 “safe” instructions between the final configuration write and the first instruction to send data to either queue.

When disabling a transmit state machine using CE microcode, it should first be ensured that all data intended for the state machine is drained from both the command and data queue.  This should leave the state machine in a state where it is waiting for a new command word but the command queue is empty.  In the sparse modes, data may be read ahead of where it is used, so it is particularly important that there is no data which is not intended for the state machine pushed onto the data queue before the state machine is correctly disabled.

It is recommended to use the oqflush mechanism for both the command and data queue.  Once that is satisfied, the state machine and output queues can be reconfigured.  There should be at least three “safe” instructions between the final configuration write and the first instruction which could push data into the queues.

## Debug access to state machine

Key state machine state is available in read-only configuration registers.  There are four 16-bit registers per state machine making up 64 bits of state.  The format is described in the table below.

**Table 21: Transmit state machine debug state**
| 63:60 | Reserved |
| --- | --- |
| 59 | Ready-to-send final.  Meaningful only in sparse modes, indicates that any ready-to-send data is for the final word in a data group |
| 58:56 | Ready-to-send halfwords needed.  Meaningful only in sparse modes. This is the count of half-wavelets needed from the output queue to complete any data group which is in the ready-to-send state. |
| 55:53 | Ready-to-send half-wavelet ready count.  Meaningful only in sparse modes. This is the count of half-wavelets that have been preprocessed and are ready to send. |
| 52:50 | Raw half wavelet valid count.  Meaningful only in sparse modes. This is the count of raw half wavelets which have been previously popped from the output queue but have not yet been processed into the ready-to-send state. |
| 49 | Data command ID.  In software-indexed sparse mode, this indicates which of the two data commands is being processed. |
| 48 | Saved command valid.  Indicates that a valid command is being processed. |
| 47:32 | Stride.  Meaningful only in hardware indexed mode |
| 31:0 | Command.  This is the currently active command, and is in the mode-dependent format of the latest command popped from the command queue.  Data counts are decremented as the transmit state machine processes them.  In hardware indexed mode, the index will be adjusted by the stride each time a data group is processed.  Note that count/index adjustments take place when the first half-wavelet of a data group is processed, but not necessarily before it is sent. |

# Fabric offramp filters

## Overview of changes from Schrodinger

The filter mechanism has been overhauled as compared to Schrodinger to accommodate the 64-bit fabric and the new wavelet-triggered task formats.  Though much of the same functionality remains, the programming model is a bit different and not all features are exactly the same.  This is a brief overview of changes.  Details are in subsequent sections.

- Sparse mode filters removed and replaced with new variable counter filter mode.
- Range filters work on a programmable or variable block size rather than always on a 2-half-wavelet block.
- Counter implementation and programming simplified.
- Independent master/slave modes eliminated (input queue slave mode Is deprecated in Heisenberg).
- Range filters limited to one per color.
- Mode for counter filters to treat ½ wavelet as full wavelet eliminated.

## Filter introduction and configuration registers

The CE has six fabric filters.  All wavelets received from the fabric offramp pass through these filters which can conditionally drop the wavelets.  Each of the filters can either be configured as a counter filter or a range filter.  Counter filters are used when wavelets arrive in a predictable repeating pattern and the tile wants to look at only some of these. The Sparse counter filters available in prior architectures are replaced with a more general mechanism which uses the standard counter filters in a variable configuration.  Range filters look at certain 16-bit fields in the data stream and drop all data associated with it when the 16-bit value is not within a programmed (min, max) inclusive range.

Each filter has eight configuration registers:

**Table 22: Filter configuration registers**
<table>
  <thead>
    <tr>
      <th><strong>Register</strong></th>
      <th><strong>Counter mode</strong></th>
      <th><strong>Range mode</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>0</td>
      <td colspan="2">Configuration 0</td>
    </tr>
    <tr>
      <td>1</td>
      <td colspan="2">Configuration 1</td>
    </tr>
    <tr>
      <td>2</td>
      <td colspan="2">Current counter value 15:0</td>
    </tr>
    <tr>
      <td>3</td>
      <td colspan="2">Pass(0)/drop(1) state (bit 6 of register),<br>Current counter value 21:16 (bits 5:0 of register)</td>
    </tr>
    <tr>
      <td>4</td>
      <td>Drop count, bits 21:16.<br>The upper 10 bits of this register are reserved.<br>Note that although the architecture is generally little-endian, drop_cnt and pass_cnt are stored in big-endian word-order format so that incrementing address writes can be used when using variable filters since writing bits 15:0 signals completion of the write.</td>
      <td>Minimum pass value.<br>While in range filter mode, the upper 10 bits of this register use the same physical register bits used by counter-mode bits pass-count[21:16] (register 6) and configuration 1 register bits [7:4].  In order to read/write the full 16-bit minimum pass, it is important to set range-mode enable to 1 <strong>before</strong> writing to this register.</td>
    </tr>
    <tr>
      <td>5</td>
      <td>Drop count, bits 15:0</td>
      <td>Maximum pass value </td>
    </tr>
    <tr>
      <td>6</td>
      <td>Pass count, 21:16.  <br>While in range filter mode, these six register bits are used as bits 11:6 of register 5 (minimum pass).  They cannot be read or written as register 6 when in range filter mode.  It is important to properly set the range filter mode bit to 0 in configuration register 0 <strong>before</strong> attempting to configure this register in counter mode.<br>The upper 10 bits of this register are reserved.<br>See note above, in register 4, regarding big vs. little endian word ordering for this register.</td>
      <td>Reserved.</td>
    </tr>
    <tr>
      <td>7</td>
      <td>Pass count, 15:0</td>
      <td>Block size for fixed block size mode.  Values 0 and 1 are illegal.</td>
    </tr>
  </tbody>
</table>

Configuration register 0 is defined as follows:

Each filter is mapped to a single color, using the 5 lsbs of configuration register 0.

**Table 22: Filter configuration register 0 format**
<table>
  <thead>
    <tr>
      <th>15:10</th>
      <th>Reserved</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>9</td>
      <td>Range filters always drop index word.  When this bit is set in range filter mode, the index word used for comparison is always filtered.  This bit should not be set when using range filter modes which use control wavelets for index comparison. It should also not be used with variable-sized WTT formats (16x2, 16x4, 8x4).</td>
    </tr>
    <tr>
      <td>8</td>
      <td>Fast fabric filter enable</td>
    </tr>
    <tr>
      <td>7</td>
      <td>Range filter mode<br>Important: Be sure to properly set this bit <strong>before</strong> programming the remaining registers.  This bit has the side effect of remapping some of the physical registers, namely to combine all bits of min-pass into a single 16-bit register while in range mode; in counter mode, those 16 bits are split across three registers and used for different things.</td>
    </tr>
    <tr>
      <td>6</td>
      <td>Reserved</td>
    </tr>
    <tr>
      <td>5</td>
      <td>Filter enable </td>
    </tr>
    <tr>
      <td>4:0</td>
      <td>Color</td>
    </tr>
  </tbody>
</table>

Configuration 1 register is defined as follows:

**22: Filter configuration register 1 format**
<table>
  <thead>
    <tr>
      <th></th>
      <th><strong>Counter filter mode</strong></th>
      <th><strong>Range filter mode</strong></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>15:8</td>
      <td colspan="2">Reserved</td>
    </tr>
    <tr>
      <td>7</td>
      <td>Enable task 28 activation for variable pass invalid</td>
      <td rowspan="4">Reserved<br>Note: If range filter mode is enabled, these 4 register bits become bits 15:12 of the min_pass register.  They cannot be read or written from config register 1.  It is important to properly set the “Range filter mode” bit in configuration register 0 before programming this register.</td>
    </tr>
    <tr>
      <td>6</td>
      <td>Enable task 28 activation for variable drop invalid</td>
    </tr>
    <tr>
      <td>5</td>
      <td>Pass count is variable</td>
    </tr>
    <tr>
      <td>4</td>
      <td>Drop count is variable</td>
    </tr>
    <tr>
      <td>3</td>
      <td>Filter control frames if count does not equal control wavelet size.</td>
      <td>Invert pass/reject sense.  When 0, values in the range <br>(min &lt;= value &lt;= max) are passed and others rejected.  When 1, the pass/reject condition is reversed.</td>
    </tr>
    <tr>
      <td>2</td>
      <td>Pass all control wavelets</td>
      <td rowspan="3">Range filter block mode:<br>0x0: Fixed-size block mode, use first ½ wavelet for filter.<br>0x1: Fixed-size block mode, use second ½ wavelet for filter.<br>0x2: Filter control wavelets and all following data wavelets using ctrl wavelet metadata<br>0x3: Filter only control wavelets on ctrl wavelet meta-data 0x4: filter using index of 4x sparse 8-bit WTT<br>0x5: filter using index of 2x sparse 16-bit WTT<br>0x6: filter using index of 4x sparse 16-bit WTT<br>0x7: Reserved</td>
    </tr>
    <tr>
      <td>1</td>
      <td>Tick counter for data wavelets</td>
    </tr>
    <tr>
      <td>0</td>
      <td>Tick counter for control wavelets</td>
    </tr>
  </tbody>
</table>

## Counter filters

Counter filters count ½ wavelets.  A full 64-bit double-wavelet will tick the counter 4 times.

The counter can be configured to tick on receipt of data wavelets, control wavelets, or both.  Only wavelets of the counter’s configured color are considered.  

In counter filter mode, the filter is either in a “pass” or “drop” state.  The current state is in bit 6 of the upper half of the current-counter-value configuration register (register 3). (0 == pass; 1 == drop)

In the drop state, the filter will drop the number of half wavelets in the counter state, (up to 4M half-wavelets).  When the counter reaches zero, the state is switched to pass and the counter reloaded from the pass\_cnt configuration register.   It will then count down to zero again; when the counter reaches zero, it will switch to the “drop” state, reload the counter from the drop\_cnt\_register, and so on.

When bit 3 of configuration register 1, “Filter control frames if count does not equal control wavelet size”, is enabled, all **control** wavelets that arrive when the counter is in the pass state with a counter value other than one which will allow exactly two more half-wavelets are rejected.  

The filter can be configured to always pass control wavelets regardless of the counter pass/drop state using bit 2 of the “configuration 1” register.

Results are undefined if both of the above configuration bits are enabled simultaneously.

Internally, the counters on Heisenberg count down whereas on prior generations, they counted up.  Software needs to be aware of this in order to program the initial state of the counter.  When in drop mode the counter runs from drop\_cnt down to 1.  When in pass mode, the counter runs from pass\_cnt down to 1.  Though the counter may be left with a value of 0 when the final half-wavelet completes the pass/drop count, the counter is reloaded before continuing.

Drop\_cnt may be zero, in which case the filter is always in pass mode.

Pass\_cnt may be zero, in which case the filter is always in drop mode.

Drop\_cnt and pass\_cnt may not be zero at the same time.

A counter value of 0 will cause the filter to immediately reload the counter with the next drop/pass count and flip the state appropriately.  This happens as soon as the next pass/drop reload value is valid even if no new wavelets arrive from the fabric.  

The drop/pass count registers automatically become invalid when configuration 0 or 1 is written.   This means that the pass/drop count registers must be written **after **configuration register 0 and 1 are initialized. See the next section on variable-mode filters for more details on pass/drop validity.

It is generally considered a programming error if a control wavelet arrives while the counter value is less than a control wavelet size from state change and the filter is programmed to tick on control.  If this does happen, the whole control wavelet will be passed if the counter is in the pass state or dropped if in the drop state.  The counter’s update algorithm is not changed and will be updated according to the number of half-wavelets in the control wavelet.

## Variable counter filters

Variable counter filters on Heisenberg replace the sparse filters on prior architectures.

Variable counter mode is a modification of counter mode.  When in counter filter mode, either the drop count, pass count, or both can be set as variable using bits in configuration register 1.

When in variable mode, the drop count and/or pass count register values are used only once.  Once the hardware counter has been loaded from a variable-mode pass/drop count register, the pass/drop count register is marked as invalid.  This transition to the invalid state can optionally trigger task 28 to signal software to reload the register.

Valid/Invalid state is maintained in a configuration register which is shared by all counter filters.

**Table 22: Filter variable mode status register**
| 15:14 | Reserved |
| --- | --- |
| 13:8 | Drop count invalid for Filter 0-5. (read only) |
| 7:6 | Reserved |
| 5:0 | Pass count invalid for filter 0-5. (read only) |

Whenever counter configuration 0 or 1 is written, pass\_cnt and drop\_cnt are marked as invalid, regardless of the filter mode.  Changes caused by writing to configuration 0/1 will **not** trigger task 28.

A write to pass\_cnt bits 15:0 will mark it valid.  A write to drop\_cnt 15:0 will mark it valid.  If using counters larger than 16 bits, it is important to write the two words in **reverse **order (msbs first) so that it doesn’t get marked as valid too soon.  Note that the address map is designed to easily accommodate this by placing the msbs at a lower address than the lsbs.  When values always fit in 16 bits, it is sufficient to initialize the upper bits to 0 at the time of initial filter configuration and only write to bits 15:0 when reloading.  When initially configuring the counter filters, it is important to set the initial drop\_cnt and max\_pass **after** setting configuration register 0/1; otherwise, they’ll lose their valid status when configuration register 0/1 is written.

When the counter gets to a state where there are fewer than four half wavelets before a state change and the next pass/drop (as appropriate) value is invalid, the fabric offramp for the filter’s color is disabled until the register becomes valid.

If the sum of remaining wavelets and the next pass/drop (as appropriate) value is less than 4, and the next-next pass/drop count is invalid, the offramp is similarly stalled.

When looking at the pass/drop counts in sequence the sum of any two consecutive values must be at least 4.  (e.g. if a drop\_cnt value is set to 1, the prior and next pass\_cnt must be at least 3.)  This prevents scenarios where there are not enough pass/drop counter values to cover a complete double-wavelet.

If the counter ticks down to zero and the next pass/drop value is invalid, the offramp for the filter’s color is disabled and the pass/drop state will remain unchanged.  Once the new pass/drop value is written, the counter is updated and the state flips.  When initializing the filter, it is important to initialize the counter state first, before any initialization of drop/pass counts so that there are no unexpected counter reloads resulting from stale state left in the counter.

## Range filters

In Range filter mode, either a control wavelet, a fixed block size between 2 and 64k half-wavelets, or a variable block size corresponding to one of the variable-sized sparse wavelet-triggered-task formats is selected. The filter looks at either the first or second half-wavelet (according to the configuration mode) of the block and compares it to the min/max pass values (config registers 4 and 5).   When (min \<= \<value\> \<= max) the block is passed; otherwise, it is rejected.  The accept/reject sense can be inverted by setting bit 3 of configuration register 1.

When using the second half-wavelet for range filters, it is required that the first and second half wavelets arrive from the fabric simultaneously.  This may require programming the output queue of the sending tile to always send even numbers of half wavelets.

When filtering on control wavelets, the task ID (lower 6 bits of the second half wavelet) is used for range comparisons; the upper bits are masked to zero. In this case, the filter can either be programmed to reject only the control wavelet itself or the control wavelet plus all data wavelets until the next control wavelet.

When filtering on non-control wavelets, all control wavelets which start on block boundaries are unconditionally passed and will not start a new block.  If a control wavelet arrives in the middle of a block, the counter is **not** decremented; the wavelet is passed or dropped according to the filter state.

The range filter uses the counter filter mechanism to complete any block drops/passes that span multiple fabric cycles.  At the end of each cycle where the range-filter’s color is used, the counter value will be loaded with the number of half-wavelets remaining in the current block and the “state” bit set in either pass or drop mode as appropriate.  A value of 0 in the counter indicates no pass/drop words remaining and a new range check should take place.  For this reason, software should generally reset the counter state to 0 when initializing a range filter.

When filtering all data wavelets following a control wavelet, the counter value will not be used.  The current pass/drop state will be set at each control wavelet and maintained until the next control wavelet.  Software must correctly initialize the initial pass/drop state if a control wavelet is not expected to be the first wavelet to arrive.

## Multiple filters on same color

It is allowed for multiple filters to be programmed for the same color.  However, only one range filter per color can be enabled, **except** that it is permitted for one filter in block-mode and another in control-mode to operate simultaneously on the same color

When multiple filters are configured for the same color, wavelets are passed only when all configured filters allow the wavelet to pass.  

## Fabric filtering

Bit 8 of configuration register 0 enables fabric filtering.  This allows many common use cases of fabric filters to be performed in the fabric without using offramp bandwidth.  Specifically:

- In counter filter mode, when the filter is in the drop state and the remaining count is \>= 4, the drops may be done in the fabric.
- In range filter fixed- or variable-size block modes, when the counter filter is in the drop state and the remaining count is \>=4, the drops may be done in the fabric.  Fabric filtering will not be enabled in the first cycle after starting a new block because of the delay to determine pass/drop state.

Fast filtering may be enabled ONLY if all of the following criteria are met:

- If there are two filters programmed for the same color, it cannot be used unless the other filter is paired.  Paired filters are 0/1, 2/3, and 4/5.  For example, if filters 2 and 3 are configured for the same, fast filtering can be used.  However, if filters 2 and 4 are used for the same color, fast filtering cannot be used.
- If there are more than two filters programmed for the same color, fast filtering cannot be used.

Any of the following conditions will cause fabric filtering to be disabled even if the fast-filter-enable configuration bit is set:

- Counter filters enabled with pass-all-control enabled.
- Range filters enabled which filter on control wavelets.

## Dynamic Filter Reprogramming

Under some conditions, it may be necessary to dynamically reprogram the fabric filters.  The following procedure should be used:

1. If the filter was previously in use, the fabric color of the previously programmed color should be quiesced.  See section **Error! Reference source not found.** for more information on draining the fabric.  Note that only the fabric queue needs to be drained, and not the input queue, so it would be sufficient, for example for the fabric color to enter the teardown-pending state.
1. The new color being programmed should also be quiesced
1. Reprogram the filter configuration registers.
1. Old/new colors can then be enabled safely.

# Exception model changes.

Heisenberg introduces an integer-divide-by-zero fault, a microthread fault, and watchpoint faults.  The reporting of floating-point exceptions has been modified relative to prior implementations, and a number of additional debug features have been added.

## Integer divide by zero

The integer divide-by-zero fault can be raised by the new IDIVU16 instruction.  This fault is not maskable.  When triggered all execution on the CE stops.  This is generally considered an unrecoverable error.

## Microthread faults

Microthread faults can be raised either by a UTERM instruction acting on a non-running thread, or by starting a new microthread that conflicts with a running thread.  This fault may be masked.  If masked, it is recorded, but otherwise no action is taken.  If unmasked all execution on the CE stops and the error is generally unrecoverable.

## Floating point exceptions

### 64-bit denormal operand

Heisenberg introduces a 64-bit denormal operand exception for double precision floating point instructions.  This applies only to 64-bit arithmetic instructions and is reported with the same timing as other floating-point exceptions.  It can be masked or unmasked.  When masked, the default hardware behavior is to treat the denormal operand as if it were a same-signed zero.

Note that FMIND/FMAXD/FABSD/FCPSD/FNEGD and all 64-bit floating point compares are not considered arithmetic operations and do not signal the denormal operand exception.  They have no special handling for denormal operands.

### Exception reporting

By default, floating-point exceptions for all instructions except for dot-product are reported in the W pipeline stage.  On past architectures, an instruction with an unmasked exception would not complete, allowing a debugger to examine the original operands in memory in cases where an original operand may be overwritten. On Heisenberg, register file writes and dcache writes happen in the X stage, which is before the exception is reported.  Main memory writes happen in the W stage and will be held off in case of an unmasked exception.   If the destination is the fabric, the data will be sent to the fabric in case of an unmasked exception.

A new mode has been added to Heisenberg to report floating-point exceptions in the X stage and prevent completion of operations with unmasked exceptions.  When this mode is enabled and any of overflow, underflow, or inexact exceptions are unmasked, any arithmetic floating-point instruction will stall for one cycle in the X stage, regardless of whether it actually has an exception.  This can result in up to a 50% performance loss, so is recommended only for debug.  

Dot product instructions can report exceptions in multiple pipeline stages.  Invalid operation exceptions are reported in .  Note that inexact exceptions are **not** reported for .  Overflow/underflow exceptions from the final round when writing to main memory are reported in the F stage, which is  cycle after W.  

In the case of an unmasked exception reported in XW, the processor will delay reporting the exception until the  empty.  Thus, if there is an unmasked exception, it can be determined where the exception was reported by looking at the pipeline status register to determine the last occupied pipeline stage.

When exceptions are masked, there is no holdoff on exception reporting unless another unmasked exception has already been detected.  This means that masked exceptions can be recorded out-of-order. 

Under control of an external debugger, it is possible to resume execution after an unmasked floating-point exception has been reported.  To resume execution, the “Resume” bit in the PCR must first be set and then the flags corresponding to all unmasked exceptions must be cleared in the PSR.

## Watchpoints

A hardware watchpoint for detecting memory writes to a specified address or address range has been added.  There is a watch point address register and a watchpoint address mask register.  Whenever there is a memory write, the address of the write is logically ANDed with the watchpoint address mask register and then compared to the watchpoint address register.  If there is a match, a watchpoint exception is raised.  If the exception is unmasked, the pipeline will stall in the E stage before the write can take place.

Under control of an external debugger, it is possible to resume execution after an unmasked watchpoint exception.  To resume execution, the “Resume” bit in the PCR must first be set and then the flags corresponding to all unmasked exceptions must be cleared in the PSR.

The RX DMA engine also monitors its writes for watchpoint matches.  In case of a match, the write will still take place and the dma\_watchpt flag in the PSR is set.  If DMA watchpoints are unmasked, both the main pipeline and the DMA engine will be stalled.  (Note that the DMA engine is stalled for all types of unmasked exceptions reported by the main pipeline too.)

Under control of an external debugger, it is possible to resume execution after an unmasked DMA watchpoint by clearing the dma\_watchpt flag in the PSR.

When an instruction writes more than 256 bits to dcache within a single cycle, watchpoints will not be detected for writes above the first 256 bits.  For example FMACHS executing wider than SIMD-16 will not detect any watchpoint matches for addresses corresponding to any operation above the 7th.

Watch point registers are shown below.  They are 32 bits, and require two words.  The lower 16 bits are at the low address.

**Table 23: DMA watchpoint address**
| 31 | Enable watchpoints |
| --- | --- |
| 30:1 | Reserved |
| 1:1 | Address\[1:1\] of watchpoint on Schrodenberg; Reserved on Heisenberg. |
| 1:0 | Address\[1:0\] of watchpoint. |

**Table 23: DMA watchpoint mask**
| 31:1 | Reserved |
| --- | --- |
| 1:1 | Address mask\[1:1\] of watchpoint on Schrodenberg; Reserved on Heisenberg. |
| 1:0 | Address mask\[1:0\] of watchpoint.  Bits which are 1 in the mask are used in the address comparison.  Bits which are zero are ignored.  Note that it is **required** for the address register to have zeros for all bits which are zero in the mask register. |

## Performance counter overflows

In order to make room in the mask/status registers, the two seldom-used (never-used?) performance counter overflow exceptions have been consolidated into a single exception on Heisenberg.

## Exception register changes

Changes to the Exception mask, PSR, and PCR registers are shown in green below.

**Table 23: Exception mask register format**
| 15 | Floating-point divide by zero exception.  When set, floating-point divide by zero exceptions are masked and the default result is returned.  When unmasked, execution is halted until external software restores normal operation. |
| --- | --- |
| 14 | Invalid operation exception.  When set, invalid operation exceptions are masked, and the default result is returned.  When unmasked, execution is halted until external software restores normal operation. |
| 13 | Inexact exception.  When set, inexact exceptions are masked, and the default result is returned.  When unmasked, execution is halted until external software restores normal operation. |
| 12 | Overflow exception mask.  When set, overflow exceptions are masked, and the default result is returned (either +/-infinity or +/- max normal).  When unmasked, execution is halted until external software restores normal operation. |
| 11 | Underflow exception mask.  When set, underflow exceptions are masked, and the default result is returned.  When unmasked, execution is halted until external software restores normal operation. |
| 10 | Double-precision FP64 denormal operand mask.  When set, denormal operand exceptions are masked and the operand treated as a zero.  When unmasked, execution is halted until external software restores normal operation |
| 9 | Watchpoint fault mask |
| 8 | Microthread fault mask |
| 7 | Reserved (Integer divide by zero cannot be masked |
| 6 | Reserved (Stack faults cannot be masked) |
| 5 | Reserved (FIFO faults cannot be masked) |
| 4 | Software generated exception mask |
| 3 | Performance counter overflow mask (combined for both perf. Counters on Heisenberg.) |
| 2 | DMA Watchpoint fault mask |
| 1 | Reserved (Single step traps cannot be masked) |
| 0 | Reserved (Breakpoint exceptions cannot be masked) |

**Table 23: Processor Status Register format**
| 15 | Floating point Divide by zero exception |
| --- | --- |
| 14 | Floating point Invalid operation exception |
| 13 | Floating point Inexact exception |
| 12 | Floating point Overflow exception |
| 11 | Floating point Underflow exception |
| 10 | Floating point double-precision denormal operand exception |
| 9 | Watchpoint fault |
| 8 | Microthread fault exception  |
| 7 | Integer divide by zero exception |
| 6 | Stack fault pending |
| 5 | FIFO fault exception pending |
| 4 | Software generated exception pending |
| 3 | Performance counter overflow (combined for both perf. Counters on Heisenberg.) |
| 2 | DMA Watchpoint exception |
| 1 | Single step trap pending |
| 0 | Breakpoint pending |

**Table 23: Processor control register**
<table>
  <thead>
    <tr>
      <th>15</th>
      <th>Non-overwriting FP exception mode.  (Unmasked Exceptions reported in X instead of W.  Can result in a 2x slowdown if overflow, underflow, or inexact are unmasked.  Floating-point-to-integer operations can also be slowed by a factor of 2 if invalid operation is unmasked.)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>14</td>
      <td>Resume from FP exception, or watchpoint exception, or software exception.</td>
    </tr>
    <tr>
      <td>13</td>
      <td>Reserved.  Function was moved to the fabric misc. config register.<br>Fabric Transmit disable.  When set, fabric transmission in all four directions is disabled, except for configuration wavelets.  The offramp is NOT disabled.</td>
    </tr>
    <tr>
      <td>12</td>
      <td>Reserved.  Function was moved to the fabric misc. config register.<br>Fabric receive disable.  When set, fabric receive is disabled in all four directions.  The fabric is in a stall state; no data will be lost.</td>
    </tr>
    <tr>
      <td>11</td>
      <td>Slow mode.  When set, only one instruction at a time is allowed beyond the C stage.  Use this mode to prevent future instructions from modify processor state (e.g DSRs) before a floating-point exception can be reported.  Note that it is no longer required to use this mode to get precise exception reporting.</td>
    </tr>
    <tr>
      <td>10</td>
      <td>Single step, macro mode.  When set, only a single instruction is allowed to complete before raising a single step trap exception.  If the instruction is a vector instruction, multiple operations may be completed.</td>
    </tr>
    <tr>
      <td>9</td>
      <td>Single step, micro mode.  When set, only a single cycle of a single instruction is allowed to complete before raising a single step trap exception.  If the instruction is a vector instruction, one cycle worth of operations (up to SIMD-8) is allowed to complete.  The “force minimum SIMD-width” bit can be used to further constrain SIMD-ness.</td>
    </tr>
    <tr>
      <td>8</td>
      <td>Reserved</td>
    </tr>
    <tr>
      <td>7</td>
      <td>Reserved.  Halfword write optimization disable moved to misc_cfg.<br>Half-word Write optimization disable.  When set, this disables an optimization feature which merges back-to-back sequential half-word writes where the first is misaligned.  There is no functional change when disabled, though there may be a slight performance impact in some cases. </td>
    </tr>
    <tr>
      <td>6</td>
      <td>Reserved.  Halfword read optimization disable moved to misc_cfg.<br>Half-word Read optimization disable.  When set, an optimization feature which pre-reads the second half of a 32-bit word when a 16-bit access ends on an odd address and addresses are stride 1.  The pre-read halfword is then used in the next cycle instead of reading it from memory.  In most cases, there will be no functional impact when disabled.  The exception is when rules regarding spacing between writes and reads of the same address within the same instruction are not followed.</td>
    </tr>
    <tr>
      <td>5</td>
      <td>BIST fetch mode.  Intended for memory BIST testing, allowing one half of memory banks to hold code/data and the other half to be under test.  Sequential fetches will leave bit 2 of the IP unchanged, skipping half of the memory banks.  For example, if IP is 0, the fetch sequence will be 0, 2, 8, 0xa, 0x10, 0x12, 0x18, 0x18, etc.   If IP is 4, the sequence will be 0x4, 0x6, 0xc, 0xe, 0x14, 0x16, 0x1c, 0x1e, etc.</td>
    </tr>
    <tr>
      <td>4</td>
      <td>Disable background execution of jmp-unconditional-direct, JV, and PFCTL instructions.  This is useful for a debugger single-stepping through a program but should normally be disabled.</td>
    </tr>
    <tr>
      <td>3</td>
      <td>Disable receiving wavelets on fabric offramp</td>
    </tr>
    <tr>
      <td>2</td>
      <td>Reserved.  Function was moved to the fabric misc. config register.<br>Disable sending wavelets to fabric onramp.</td>
    </tr>
    <tr>
      <td>1</td>
      <td>Force minimum SIMD width.  When set, the processor will limit SIMD execution to SIMD-1.</td>
    </tr>
    <tr>
      <td>0</td>
      <td>Suspend main thread.  Microthreads may still execute unless they are also suspended.</td>
    </tr>
  </tbody>
</table>

## Exception reporting

Exception reporting in Heisenberg has been enhanced to give much more debugging information than in prior architectures.  

When any unmasked exception is reported, the processor pipeline is stalled.  In the case of C stage exceptions, it is stalled only for instructions behind the exception-causing instruction.  For other types of exceptions, the excepting instruction is also stalled and not allowed to complete.

The Exception IP register has been replaced with a “C stage Exception IP” register which is updated only by C-stage exceptions (breakpoint, single step, FIFO fault, and UT fault).  Unlike on prior architectures, it is NOT updated under any other conditions.  The format of the register has been modified slightly from Schrodinger.

**Table 23: C stage Exception IP register**
| 15 | Meaningful only for single-step traps.  Operation is complete.  If the instruction causing the exception is complete (meaning it did not suspend execution), this bit will be set.  If the instruction is only partially complete (meaning it is suspended and can wake up again), this bit will be cleared.  Note, that, for example, an operation terminated by a FIFO jump is considered “complete” since the instruction did not suspend. |
| --- | --- |
| 14: | IP or ut\_id.  If bits , then the instruction is a microthread and bits :1 are the microthread ID.  Otherwise, bits 14: are the IP of the instruction.  (Note that 0 is always 0). |
|  |  |

The IP of all instructions in the pipeline in stages C, D, R, E, M, X, W, F2 can be read from registers.  Each of these registers looks like this:

**Table 23: Generic IP register format (C, D, R, E, M, X, W, F2)**
<table>
  <thead>
    <tr>
      <th>15</th>
      <th>Valid – Indicates there is an instruction in the pipeline stage</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>14:</td>
      <td>IP or ut_id.  If bit , then the instruction is a microthread and bits :1 are the microthread ID.  Otherwise, bits 14: are the IP of the instruction.  (Note that 0 is always 0).<br>If the “Valid” bit is cleared, this will be the IP of the last instruction to enter the corresponding pipeline stage.</td>
    </tr>
    <tr>
      <td></td>
      <td></td>
    </tr>
  </tbody>
</table>

When an unmasked exception is reported, the IP of the instruction causing the exception can be determined by reading the appropriate IP register.

- Breakpoints, single-step exceptions, stack fault exceptions, and ut\_fault exceptions will be recorded in the exception IP register.
- DMA watchpoints, performance counter overflows, and software interrupts do not have an IP associated with them.
- The IP of Integer divide-by-zero and non-DMA watchpoints will be recorded in the E-IP register.
- The IP of instructions causing unmasked floatingpoint exceptions will be in the X,  IP registers.  hey will be recorded in X if non-overwriting-FP exception mode is enablednon-overwriting-FP exception mode is disabled.
- instructions can report exceptions in F.  The IP of the instruction reporting the unmasked exception can be determined by finding the oldest valid instruction in the pipeline.  (F is older than W).

The status of the entire pipeline is in the pipeline status register.  This is substantially the same as it was on Schrodinger

**Table 23: Pipeline status register**
| 15 | Pipeline is stalled because of unmasked exceptions |
| --- | --- |
| 14 | Main thread is suspended |
| 13 |  |
|  |  |
| 11 | F2 stage valid |
| 10 | R stage is partial (same instruction in both D and R; this happens when there are memory read conflicts on some banks but not others) |
| 9 | W stage valid |
| 8 | X stage valid |
| 7 | M stage valid |
| 6 | E stage valid |
| 5 | R stage valid |
| 4 | D stage valid |
| 3 | C stage valid |
| 2 | Microthread is ready in F stage |
| 1 | Main thread is ready in F stage |
| 0 | PF stage valid |

## Pipeline stepping using sw\_intrpt

On Heisenberg the sw\_intrpt fault can be used to cause the pipeline to advance 1 step at a time.  This is different from single-step traps in that in single-step mode, a single operation is launched and allowed to advance all the way down the pipeline, but future instructions are held off.  In pipelined single-step mode, the pipeline can be completely full, but is allowed to advance only one cycle at a time.

The enable this mode, the sw\_intrpt flag should be set (by writing the sw\_intrpt register) and the exception unmasked.  The pipeline will immediately freeze.  Writing a “1” to the resume bit in the PCR will allow the pipeline to advance for exactly one cycle.  Note that if there is nothing in the pipeline the result bit will remain set until something appears.

This mode could be useful for a debugger which wants to single-step after an unmasked floating-point exception or watchpoint exception.  In both of those cases, the excepting instruction is already passed the point where the normal single-step mode would work and other instructions may already be in the pipeline behind them.

# DMA

Heisenberg introduces a DMA engine which allows data to be moved between the fabric and main memory without executing instructions on the main datapath.  There are four DMA threads for moving data from fabric to memory (RX DMA) and another four threads for moving data from memory to fabric (TX DMA).  These threads run asynchronously to each other and to the main pipeline and arbitrate with the main pipeline for access to main memory, input queues, and output queues.

An RX DMA thread reads data from an input queue and writes it to memory.  The thread is programmed with an input queue ID, a transaction length, and a destination address vector; the destination may be a 1-D memory  a FIFO.  Each cycle, the RX DMA engine selects a thread which is ready, reads data from the input queue and makes a request to write the data to memory.  Up to 8 half-wavelets can be transferred per request, but can be limited to less than that by a number of factors:

- Availability of data in the input queue
- Remaining length of the transaction
- In the case of 2-D transaction length, the remaining length in dimension-1 of the length
- Space availability in the destination FIFO.
- Accesses starting at odd addresses in memory are limited to 7 half-wavelets.

Note that FIFO wraparound does **not** limit the request size; part of the request may be at the end of the FIFO and part at the beginning.

If the requests are able to complete immediately, one new request can be issued every cycle.  However, if memory bank conflicts or input queue conflicts with the main pipeline prevent the request from completing, the request rate will be lower.  At most two requests may be pending at a time.  Requests may write memory out-of-order, and only parts of a request may complete in a given cycle depending on memory bank conflict conditions.

A TX DMA thread reads data from memory and writes it to an output queue.  The thread is programmed with an output queue ID, a transaction length, and a source address vector.  The source address vector may be a 1-D vector or may be from a FIFO.  Each cycle, the TX DMA engine selects a thread which is ready and makes a request to read the data from memory.  Up to 8 half-wavelets can be transferred per request, but can be limited to less than that by a number of factors:

- Availability of space in the output queue
- Remaining length of the transaction
- In the case of 2-D transaction length, the remaining length in dimension-1 of the length
- Availability of data in the source FIFO.
- Accesses starting at odd addresses in memory are limited to 7 half-wavelets.

If the requests are able to complete immediately, one new request can be issued every cycle.  However, if memory bank conflicts or output queue conflicts with the main pipeline prevent the request from immediately completing, the request rate will be lower.  At most two requests may be pending at a time.  Requests may finish reading from memory out-of-order, and only parts of a request may finish reading in a given cycle depending on memory bank conflict conditions.  In these cases, data is held pending until all reads of the request are complete, and only then is it pushed to the output queue.  Requests are always pushed to the output queues in order even if reads complete out-of-order.

## DMA programming model overview

Each thread has a thread descriptor which provides address, length, modes of operation, etc.  These descriptors are similar to DSRs.  DMA threads can either access a 1-D array in main memory or may use a FIFO.  When a FIFO is used, the FIFO is described by  DMA descripto.  When using a -D array, 

Before initializing a new DMA thread, the thread must be known to be idle (either blocked or not activated).  If a thread could possibly be already active, it must either be blocked with a BLK instruction or terminated with a UTERM instruction before beginning initialization.  Additional requirements apply when either the old or new thread is FIFO mode.  See section  and  for more details.

To start a DMA thread, software must first LDDMAD instruction to load the DMA descriptor.

Each DMA thread is similar to a task in that in order to run it has to be activated and it has to be unblocked.  When the LDDMAD instruction is executed, an initial state for activate and block is loaded; in the simplest case, the LDDMAD instruction both activates and unblocks the thread, and it can begin executing without any further action required.  Otherwise, if it is either not activated or is blocked, or both, something else must activate and/or unblock it.  This state can be manipulated directly ACTVT/BLK/UBLK instructions or can happen as a side effect of instruction completion for those operand types that allow it (e.g. fabric vectors, FIFOs), or as a side effect of another DMA thread’s completion.

Once a thread starts running, it generally continues to run until its length counts down to zero at which point it terminates and can optionally activate or unblock a task, DMA thread, or microthread.  If the thread is in auto-restart mode, it will reload its length with the value initially provided by the LDDMAD instruction and continue execution (i.e. it will remain in the activated state).  If auto-restart is disabled, it reloads its length, but deactivates itself.  It can also optionally self-block when its length counts down to zero.

DMA threads may use either a 1-D or 2-D length.  2-D length can be used to perform padding skip, similar to 2-D padding skip DSRs, and can be used to insert periodic sideband-advance, sideband-reset, flush, and control wavelets on the fabric for TX DMA threads

## DMA descriptors

The DMA descriptor format is shown below.

**Table 24: DMA descriptor format**
<table>
  <thead>
    <tr>
      <th></th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <td>63</td>
      <td>Initial activation state (1 == activated; 0 = deactivated).  This bit can be written only by LDDMAD instructions; configuration writes to the descriptor ignore writes to this bit.  Configuration reads return the current activation state.</td>
    </tr>
    <tr>
      <td>62</td>
      <td>Initial block state (1 == blocked; 0 == unblocked). This bit can be written only by LDDMAD instructions; configuration writes to the descriptor ignore writes to this bit.  Configuration reads return the current block state.</td>
    </tr>
    <tr>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <td></td>
      <td>Task or thread to activate/unblock at end of dimension one of a 2-D vector.  Applies only  in 2-D mode and does not apply at the end of dimension 2.  Uses same encodings as the task/thread to unblock at the end of a vector (bits 38:33, below).  0x1f to disable the feature.</td>
    </tr>
    <tr>
      <td></td>
      <td>Activate (1), or Unblock (2) at end of dimension 1 using the task/thread ID defined above.</td>
    </tr>
    <tr>
      <td></td>
      <td>Self block at the end of dimension 1.  Applies only to 2-D vectors and does not apply at end of dimension 2.</td>
    </tr>
    <tr>
      <td>4</td>
      <td>Padding skip enable.  When set, the address will advance to the next 16-word aligned boundary after the address of the final word consumed.  In 2-D mode, this applies at the end of dimension-1, including the final one.  In 1-D mode, it applies at the end of the one-and-only dimension.</td>
    </tr>
    <tr>
      <td>4:4</td>
      <td>2-D length mode.  If 2-D mode is enabled, the length is defined by a pair of integers with the dimension-1 length in the lsbs and the dimension-2 length in the msbs.  The total length is (dim_1_length * dim_2_length).<br>00 = 1-D mode<br>01 = 12.4 mode (12 bits for dim_2_length, 4 bits for dim_1_length)<br>10 = 8.8 mode (8 bits for dim_2_length, 8 bits for dim_1_length)<br>11 = 4.12 mode (4 bits for dim_2_length, 12 bits for dim_1_length)</td>
    </tr>
    <tr>
      <td>4</td>
      <td>Auto-restart.  When set, the thread will remain in the activated state when length counts down to zero.  When not set, the thread deactivates itself when length counts down to zero.  Regardless of this mode, the length is always reloaded from the initial value loaded by the LDDMAD instruction. </td>
    </tr>
    <tr>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <td>4</td>
      <td>Self-block at end.  In 2-D mode, it applies only at the end of dimension 2.  In 1-D mode, it always applies at the end of the one-and-only dimension.</td>
    </tr>
    <tr>
      <td>4</td>
      <td>Priority.  This defines the DMA thread’s priority, but only with respect to other DMA threads of the same type.</td>
    </tr>
    <tr>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <td></td>
      <td>Activate/unblock color.  The task/uthread/dma thread identified by this value is activated or unblocked (according to bit 32) when the thread completes. If initial length is zero (1-D mode), the activate/unblock action takes place as soon as the thread starts.  Values 0-30 are for main thread tasks, value 31 disables the feature; Values 32-35 for RX DMA; Values 40-43 for TX DMA, values 48-59 for microthreads.  All other values are undefined.</td>
    </tr>
    <tr>
      <td></td>
      <td>Activate (1) or Unblock (0), in conjunction with the color defined above.</td>
    </tr>
    <tr>
      <td></td>
      <td>FIFO wrap bit.  Meaningful only in FIFO mode.  Updated dynamically as the DMA thread is processed; this bit will flip each time the FIFO wraps around.</td>
    </tr>
    <tr>
      <td>30:16</td>
      <td>Address.  This field is dynamically updated as the DMA thread is processed.  It is incremented for every word processed.  In FIFO mode, it will follow the rules of FIFO wraparound.  The address range accessed by the descriptor must be confined to main memory.  Dcache and configuration space cannot be accessed by DMA.</td>
    </tr>
    <tr>
      <td>15:0</td>
      <td>Length of DMA transaction, measured in 16-bit words.  Two copies of this are maintained by the hardware.  The first is static and is used for reload at completion of the thread, or for reload of dimension-1 at the end of dimension-1 in 2-D mode.  The second copy is dynamically updated as the DMA thread is processed.  Both copies are loaded with the same value by a LDDMAD instruction, but the two copies are separately readable and writable with configuration writes.<br>In 1-D mode, this is the total number of words to process.<br>In 2-D mode, dimension-1 is encoded as (dim_1_length-1); dimension-2 is encoded as (dim_2_length).   For example (dim_2_length, dim_1_length) = (5,5) means process a 5x6 element array.<br>Note that unlike DSR length, infinite length is not supported.  Setting the auto-restart bit will effectively run the thread with infinite length, though.<br>In 1-D mode, length 0 threads immediately terminate, and any activate/unblock/self-block side effects take place without transferring data.  Note that if auto-restart is enabled, it will auto-restart, and if the reload length is also zero, it will be in a permanent loop of terminating and restarting without transferring any data.  <br> In 2-D mode, zero length in dimension 2 is considered to be max-representable, plus 1.  E.g. in 8.8 mode, a zero dim-2 length means 256.</td>
    </tr>
  </tbody>
</table>

## DMA FIFOs

When in FIFO mode (bit of the descriptor is set), The DMA thread either pushes to (RX DMA) or pops from (TX DMA) a FIFO.  The other side of the FIFO can either be an opposite-type DMA thread (buffer mode) or can be accessed from the main datapath by a DSR.  When accessed from the main datapath, the DSR format is identical to a normal circular buffer/FIFO DSR except that the “type” field where the XDSR ID is normally kept should be 0b1100.  s1ds0-sds3 must be used in conjunction with RX DMA threads 0-3 respectively; dds0-dds3 must be used in conjunction with TX DMA threads 0 -3 respectively.  No other DSRs may use DMA FIFOs.   Note that there is no provision for these FIFOs to be used by the main datapath when not paired with the DMA engine.  (e.g. dds0/s1ds0 cannot be used as a FIFO pair on the main datapath.)

When in FIFO mode, descriptor .  When used with main thread instructions, the DSR ID is used to select the DMA descriptor.  When used in buffer mode, the RX and TX DMA threads should have identical FIFO base and limit and both should be in buffer mode.

Most of the bitfields are the same as those in the FIFO XDSR and detailed explanations are not repeated here.  The fields that are labeled as for the “Main datapath” are not used directly by the DMA engine; they are used only when executing instructions using DMA FIFOs on the main datapath.  Noticeable differences from XDSR FIFOs are that the base is always 32-word aligned, the FIFO is always a multiple of 32 words in size, and there is no provision for the main datapath to activate a task on push/pop.

**Table 24:**
|  |  |
| --- | --- |
|  |  |
|  |  |
|  |  |
|  |  |
|  | Task to activate when DMA engine’s words-required drops to zero. |
|  | Dimension format for main datapath 4-D mode |
|  | Main datapath 4-D mode |
|  | Main datapath SIMD-256 mode |
|  |  |
|  | Main datapath activate/unblock on-terminate color |
|  | FIFO limit\[1:5\].  Limit 4:0 is always 0x1f |
|  | FIFO base\[1:5\].  Base 4:0 is always 0 |

**24**
|  |  |
| --- | --- |
|  |  |

## Resource synchronization

Main memory, input queues, and output queues are all shared between DMA and the main datapath.  Because these run asynchronously, there are several rules that apply to guarantee consistent results.

### Main memory

Before a DMA thread which reads or writes main memory can begin, all reads and writes from the main data path and other DMA threads must have completed.  Once the DMA thread starts, the main datapath and other DMA threads may not access the memory region used by the DMA thread until it completes.  The only exception to this is that FIFOs can be used to safely share a memory region.

In order to meet the requirement that all main datapath operations have been completed before starting a DMA thread, the hardware delays activation of DMA threads until all instructions prior to the one causing the activation have completed, including writing of any posted writes back to memory.  DMA threads can be activated by any of these main pipeline events:

- An ACTVT instruction
- As a side effect of a LDDMAD instruction
- As a side effect of completion of a vector instruction which supports activate-on-done.  (e.g. fabric vector or FIFO DSRs)

In order to meet the requirement that all DMA operations have been completed before the main datapath or another DMA thread is allowed to access the memory region without restrictions, the DMA operation must complete.  At completion, it can activate or unblock a task, DMA thread, or microthread.  The activate/unblock action is delayed by hardware until all related transactions are complete, including writeback of posted writes to main memory.  The activate/unblock event is the signal that the DMA engine has released ownership of the memory region.

### Main memory FIFOs

Main memory can be shared either between the main datapath and DMA or between two DMA threads by using a FIFO.  When FIFOs are used, hardware guarantees consistency through a number of mechanisms.  Note that **only** DMA-FIFO DSRs can be used to share memory; access to DMA FIFO memory by the main datapath through any other mechanism will give indeterminate results.

#### RX DMA FIFO, paired with main datapath

For each RX DMA FIFO, a total of four address pointers are maintained:

- The write pointer, maintained in the DMA engine.  This is a pointer to the next address the DMA engine will write data to.  It is updated as soon as a request is made, but before the request has actually completed.
- A shadow copy of the write pointer, also maintained in the DMA engine but used by the main datapath logic.  This pointer is a delayed version of the write pointer and is updated only when write requests have completed. The main datapath uses this pointer to help determine the amount of data remaining in the FIFO before it becomes empty.
- The read pointer, maintained in the src1 DSR, used by the main datapath.  This pointer is updated early in the main pipeline, before the actual FIFO pop takes place.  It is used by the main datapath address calculation logic both to determine what the next address to push is and to help determine the amount of data remaining in the FIFO.
- A shadow copy of the read pointer, maintained in the DMA engine.  This pointer is a delayed version of the pointer in the DSR.  It is updated only when a FIFO read completes.  In this case completion means only that the data has been read from memory; the instruction using the data will not yet be complete when the update happens.  The DMA engine uses this pointer to help determine the amount of space available to be written to the FIFO.

When the DMA engine is writing to an RX DMA FIFO, it determines the amount of space available in the FIFO using its own write pointer and the shadow read pointer.  At the end of each cycle where the DMA engine is pushing or attempting to push to the DMA FIFO and there are not sufficient words in the FIFO to complete the next transaction at full width (see below for details on what this means), it sets FIFO-words-required-for-dma (FWR:D) and FIFO-full-width-words-required -for-dma (FFWWR:D) according to the number of words needed for its next operation and according to the space remaining in the FIFO as calculated using these two pointers.  FWR:D is normally set to at most 1, but can be up to 15 for padding skip FFWWR:D is normally set to at most 8 but can be up to 15 for padding skip operations.  Register state for both is 4 bits.  Whenever the shadow read pointer is adjusted (because a main pipeline read completes), both FWR:D and FFWWR:D are decremented, but not below zero, by the same amount that the shadow read pointer is incremented.  

When the main datapath is reading from an RX DMA FIFO, it determines the amount of data available in the FIFO using its own read pointer and the shadow write pointer.  When an instruction in the main datapath which is popping or attempting to pop from the DMA FIFO is suspended or terminates because of a FIFO empty jump, it sets FIFO-words-required-for-main-pipeline (FWR:M) and FIFO-full-width-words-required-for-main-pipeline (FFWWR:M) according to the number of words needed for its next operation and according to the data remaining in the FIFO as calculated using these two pointers.  Both of these values can be set to at most 16, and the register state is 5 bits each.  Whenever the shadow write pointer is adjusted (because a DMA write completes), both FWR:M and FFWWR:M are decremented, but not below zero, by the same amount that the shadow write pointer is incremented.  The DMA engine can optionally activate a task when FWR:M changes from non-zero to zero; this is useful if the main datapath performs a FIFO jump on empty and needs to have a task activated to restart.

FWR:M and FFWWR:M are used by the thread arbitration logic to determine when a microthread or the main thread is ready for execution.  FWR:M must be zero for a thread which reads from the FIFO to be considered ready.  FFWWR:M is used to indicate there are enough words to execute at full width; microthreads can optionally be put in a mode where they execute at low priority if unable to execute at full width.

FWR:D and FFWWR:D are used by the DMA thread arbitration logic to determine when a DMA thread is ready for execution.  FWR:D must be zero for the thread to be considered ready.  FFWWR:D determine whether or not the amount of space available allows the thread to execute at full width.  If FFWWR:D is non-zero, and partial-SIMD-low-priority mode is enabled in the DMA descriptor, the thread will arbitrate at low priority.

The number of additional words required for execution is calculated by the DMA engine as follows:

1. If terminating because a padding skip operation would cause the FIFO pointers to cross, both FWR:D and FFWWR:D are set to the number of words required for the other pointer to advance to the next 16-word boundary (more details in sections 10.11.4.2 and .)  **Otherwise:**
1. Determine amount of space remaining in the FIFO (space\_avail).
1. Determine maximum number of words that can be consumed by the next request (max\_consume).  This is min(next\_address\_odd ? 7 : 8, dim\_1\_length) where dim\_1\_length is the value after adjusting for whatever is consumed by the current request, and after any length reload that happens if the current cycle completes dimension 1 (or end of vector for 1-D mode).  In case of completion of a 2-D vector and the reloaded dimension-2 length is zero, max\_consume is zero.
1. If (max\_consume \< space\_avail) then FFWWR:D is set to zero.
1. Otherwise, FFWWR:D is set to (max\_consume – space\_avail)
1. If (space\_avail == 0) && (max\_consume != 0), FWR:D is set to 1; otherwise, it is set to zero

Rules for setting FWR:M and FFWWR:M are the same as for any other main-thread FIFO and are not repeated here.

#### TX DMA FIFO, paired with main datapath

FIFO operations for the TX DMA FIFO are similar to the RX DMA FIFO but with the roles played by the main datapath and the DMA engine reversed.

- The write pointer, maintained in the destination DSR, used by the main datapath.  This pointer is updated early in the main pipeline, well before the actual FIFO push takes place.  It is used by the main datapath address calculation logic both to determine what the next address to push is and to help determine the amount of space remaining in the FIFO.
- A shadow copy of the write pointer, maintained in the DMA engine.  This pointer is a delayed version of the pointer maintained in the DSR.  It is updated only when a FIFO push actually completes.  The DMA engine uses this pointer to help determine the number of words available to be read from the FIFO.
- The read pointer, maintained in the DMA engine.  This is a pointer to the next address the DMA engine will request data from.  It is updated as soon as a request is made, but before the request has actually completed.
- A shadow copy of the read pointer, also maintained in the DMA engine but used by the main datapath logic.  This pointer is a delayed version of the read pointer and is updated only when read requests have completed. The main datapath uses this pointer to help determine the amount of space remaining in the FIFO before it becomes full.

When the main datapath is writing to a TX DMA FIFO, it determines the amount of space available in the FIFO using its own write pointer and the shadow read pointer. When an instruction in the main datapath which is pushing or attempting to push to the DMA FIFO is suspended or terminates because of a FIFO full jump, it sets FIFO-words-required-for-main-pipeline (FWR:M) and FIFO-full-width-words-required-for-main-pipeline (FFWWR:M) according to the number of words needed for its next operation and according to the space remaining in the FIFO as calculated using these two pointers.  Both of these values can be set to at most 16, and the register state is 5 bits each.  Whenever the shadow read pointer is adjusted (because a DMA read completes), both FWR:M and FFWWR:M are decremented, but not below zero, by the same amount that the shadow read pointer is incremented.  The DMA engine can optionally activate a task when FWR:M changes from non-zero to zero; this is useful if the main datapath performs a FIFO jump on full and needs to have a task activated to restart.

When the DMA engine is reading from a TX DMA FIFO, it determines the amount of data available in the FIFO using its own read pointer and the shadow write pointer.  At the end of each cycle where the DMA engine is popping or attempting to pop from the DMA FIFO and there are not sufficient words in the FIFO to complete the next transaction at full width, it sets FIFO-words-required-for-DMA (FWR:D) and FIFO-full-width-words-required-for-DMA (FFWWR:D) according to the number of words needed for its next operation and according to the data remaining in the FIFO as calculated using these two pointers. FWR:D can be set to at most 1 and FFWWR:D can be set to at most 8, and the register state is 1 bit and 4 bits respectively.  Whenever the shadow write pointer is adjusted (because a main pipeline write completes), both FWR:D and FFWWR:D are decremented, but not below zero, by the same amount that the shadow write pointer is incremented.

Usage of FFWWR and FWR are analogous to the description in the RX DMA FIFO.

Rules for setting FFWWR:D and FWR:D are also analogous to the rules laid out in the description of the RX DMA FIFO.

#### Buffer mode FIFOs.

In buffer mode, an RX DMA thread is paired with a TX DMA thread.

The RX DMA engine maintains its own write pointer.  A copy of the shadow read pointer is maintained in both the RX DMA engine and the TX DMA engine.  Both copies should always be identical, though the one in the RX DMA engine is the one actually used.

The TX DMA engine maintains its own read. A copy of the shadow write pointer is maintained in both the RX DMA engine and the TX DMA engine.  Both copies should always be identical, though the one in the TX DMA engine is the one actually used.

Perhaps somewhat non-intuitively, The FFWWR:D and FWR:D logic is **unused** in both the TX and RX DMA engines when in buffer mode.  FWR:M and FWWR:M in the RX DMA engine is set by the TX DMA engine and decremented by the RX DMA engine; it is used by the TX DMA engine to determine thread readiness.  Likewise, FWR:M and FFWWR:M in the TX DMA engine is set by the RX DMA engine and decremented by the TX DMA engine; it is used by the RX DMA engine to determine thread readiness.

#### Reusing DMA threads which were previously in FIFO mode

Before a DMA thread which was previously in FIFO mode can be reused, both the DMA side and main thread side of the FIFO must be cleanly terminated.

It must be guaranteed that the DMA thread to be used has been terminated using a UTERM instruction if the thread could possibly be running.  Any microthread or other DMA thread which pushes (TX DMA) or pops (RX DMA) the DMA FIFO used for the thread must be terminated or suspended.  If it is possible for a prior instruction pushing to a TX DMA FIFO to have pushed data which was not consumed by the previously running DMA thread, a PFCTL instruction must be executed to flush all pending writes from the pipeline.

#### Initialization of FIFO DMA threads

This section applies when loading new descriptors, either DSR or DMA, which are used by a DMA FIFO.  The full sequence is **not** required if only the descriptor length is being modified so that a terminated thread can be restarted.  In that case, it is sufficient to write the length and then activate the thread.

The recommended sequence is:

#### DMA FIFOs with padding skip

When using a DMA FIFO with padding skip enabled, it is important to be aware of some perhaps unexpected behavior that can happen near the end of dimension-1 when the FIFO is nearly full (pushes, RX DMA) or empty (pops, TX DMA) and the other FIFO pointer is in the memory region which will be skipped over by the padding skip.  The behavior here is similar to what happens with 4-D FIFOs in the main datapath and is described in Section 10.11.4.2.

The only differences are:

- Operand size is always 16-bit, so dimension-1 length \<=8 is always used as a condition for enabling push/pop inhibition.
- FIFO wraparound does not impact whether or not push/pop inhibition is enabled.

### Input queues

Before an input queue can be used by the DMA engine, the queue must be blocked from the task picker.  Unlike microthreads, which auto-block an input queue when a microthread starts which reads from the queue, there is no auto-block for DMA threads.  The queue must be explicitly blocked.

Before running an RX DMA thread, all microthreads which access the DMA thread’s input queue must be terminated or blocked.  Once an RX DMA thread starts (i.e. it becomes both activated and unblocked), it owns the input queue.  The main pipeline may not read from the queue.  Ownership of the queue is not relinquished until the DMA thread terminates or is blocked (possibly by a self-block).  Generally, the activate/unblock side effect of thread termination is the signal that ownership is relinquished.

### Output queues

Before running a TX DMA thread, all microthreads which access the DMA thread’s output queue must be terminated or blocked.  Once a TX DMA thread starts (i.e. it becomes both activated and unblocked), it owns its output queue.  The main pipeline may not write to the queue.  Ownership of the queue is not relinquished until the DMA thread terminates or is blocked (possibly by a self-block).  Generally, the activate/unblock side effect of thread termination is the signal that ownership is relinquished.

### Forceful DMA thread termination

A UTERM instruction can be used to terminate a DMA thread (place it in the deactivated state).  A UTERM of a DMA thread will drain all prior instructions from the pipeline so that any pending activate/unblock actions on the thread can complete.  It will then prevent any future instructions from executing until the UTERM has completed and all transactions belonging to the terminated thread have completed.  Once the UTERM is completed, it is safe to reclaim any resource previously owned by the terminated thread.

### Blocking a DMA thread

DMA threads can be blocked with the BLK instruction.  When a DMA thread is blocked, no further instructions are allowed to enter the pipeline until all pending transactions from the thread have completed.  After the block, it is safe to access resources previously owned by the DMA thread.

### Clean termination of infinite or oversized-length RX DMA threads

While the hardware supports infinite length threads, or threads programmed with a length greater than the actual number of words received, it is difficult to terminate them at a clean boundary.  If there is some higher-level software mechanism that can determine that all data has been received successfully, then a simple UTERM as described in section  can be used.

Alternatively, if the data stream terminates with a teardown wavelet, the following procedure can be used:

1. Wait for teardown pending either by polling or using task 29.
1. Make sure the input queue is drained either by polling or using the iqflush mechanism.  The task 29 join feature can be used to combine steps 1 and 2.
1. Issue a UTERM or BLK instruction.  This instruction will stall until all DMA writes are flushed to memory.

If the DMA thread was writing to a FIFO which is serviced by a microthread, and you wish to wait for the microthread FIFO handler to complete, QEMPTY can be used to poll the FIFO status.  Note that until steps 1-3 are completed, QEMPTY results are unreliable since the FIFO pointer used by the instruction may not reflect data still in the fabric, input queues, or uncommitted memory writes.

### Clean termination of infinite or oversized-length TX DMA threads

Similar to RX DMA, it can be difficult to determine when a TX DMA thread is done if the descriptor’s length is greater than the number of words ultimately transmitted.  If there is some higher-level software mechanism that can determine all data has been transmitted successfully, then a simple UTERM as described in section  can be used.

Alternatively, first it must be determined that all writes are complete. The only way it makes sense to use an infinite-length or length-too-long TX DMA thread is in FIFO mode.  In this case, and not in buffer mode, follow these steps:

1. Wait for whatever pushes the FIFO to be complete.
1. Issue a PFCTL instruction with the “write flush” bit set.  This will force all main thread writes to complete.
1. Monitor the TX DMA Engine’s FIFO-words-required for DMA (FWR:D) via configuration reads, and wait for it to be non-zero.  This guarantees the FIFO is empty.
1. Issue a UTERM or UBLK instruction.  This instruction will stall until all DMA reads are flushed to the output queues.  Note that it does not guarantee they are drained from the output queues.

If in buffer mode, first follow the procedure for clean termination of the paired RX DMA thread, then follow steps 3 and 4 from above except that instead of monitoring the TX DMA engine’s FWR:D, monitor the **RX **DMA engine’s FWR:**M** register.

### Live lock

In the unusual case where there is a live-lock situation where, for example, two DMA threads ping-pong back and forth activating each other, a UTERM may not be effective.  In this case, a BLK instruction could be used to disable the threads.  In the really unusual case where the live-lock loop includes both automatic activation and unblocking, it may be necessary to execute a LDDMA instruction with zero length which itself has no activate/unblock side effects in order to break the live-lock loop.  

## Resource arbitration

### Main memory arbitration

Main memory can get read and write requests from the main datapath, read requests from the prefetcher, write requests from the RX DMA engine, and read requests from the TX DMA engine.  The memory is organized as four logical banks, each with two physical banks which are 32 bits wide. Bank assignment is shown in the table below.

**Table 24: Bank assignment of memory addresses**
| Address lsbs | Logical bank | Physical bank within logical bank |
| --- | --- | --- |
| 0b0000, 0b0001 | 0 | 0 |
| 0b0010, 0b0011 | 1 | 0 |
| 0b0100, 0b0101 | 2 | 0 |
| 0b0110, 0b0111 | 3 | 0 |
| 0b1000, 0b1001 | 0 | 1 |
| 0b1010, 0b1011 | 1 | 1 |
| 0b1100, 0b1101 | 2 | 1 |
| 0b1110, 0b1111 | 3 | 1 |

Each logical bank tracks two outstanding 32-bit DMA read requests and two outstanding 32-bit DMA write requests (requests may also be 16 bits in size and specify a half-bank.)  Each logical bank can perform at most one 32-bit DMA read per cycle.  Even if both physical banks are available and there are DMA requests to the two different physical banks, only one read DMA can happen at a time.

 Writes of the two physical banks within a logical bank are independent.  If both banks are available and there are two DMA writes pending to two different banks, both can happen in the same cycle.

A final arbitration algorithm is TBD.  It will include some amount of programmability for assigning priorities and timers for guaranteeing forward progress.

### Input queue arbitration

Reads of the input queues for purposes of task start use a dedicated read port and do not conflict with the DMA engine.  It is, however, required that input queues in use by the DMA engine are blocked so that the task picker does not try to read them.

Input queue reads for microthread or main thread input fabric vectors use the same read port that DMA reads use.  The main thread always gets priority; any time a fabric vector needs to be read from an input queue, new RX DMA requests are stalled.

### Output queue arbitration

The TX DMA engine and the main pipeline share the logic which is used to push to the output queues.  TX DMA requests take precedence over the main pipeline.  When there is contention, the main pipeline is stalled.

## Configuration access to DMA engine

The DMA descriptor and extended DMA descriptor can be read and written from configuration space.  The length to use for reload is also readable/writable from configuration space.  The current state of FIFO-words-required is readable from configuration space but is not writable.

Writes to configuration state used by running DMA threads will result in undefined behavior.

When writing to the DMA descriptor using configuration accesses, the length reload value is **not **updated on write of the descriptor length; it must be separately written.

The activate/unblock state of a DMA thread (bits 62 & 63 of the descriptor) can be read using configuration reads, but configuration writes are ignored.

When writing to using configuration accesses, FIFO words-

When writing to a src1 DSR address or destination DSR address through configuration space which is paired with a DMA FIFO not in buffer mode, the shadow address in the DMA engine is also written

When writing to a DMA descriptor address through configuration space which is paired with the other DMA engine in buffer mode, the shadow address register used by the other DMA engine is also written

Configuration writes to a DMA descriptor’s address will update both the local address and the shadow address used by paired FIFOs.

## DMA thread arbitration

Each DMA engine can make one request per processor cycle to main memory.  This request can be for up to 16-bit words.  Each DMA engine can have at most two outstanding requests at a time.  

When there are multiple threads waiting to be serviced, the arbiter will prioritize high-priority threads over low priority threads.  Within the group of high-priority threads, threads are serviced in a round-robin fashion; same for low-priority threads.  In order to prevent starvation of low-priority threads, there is a mechanism which boosts the priority of low-priority threads once they’ve been waiting for too long.  

There is also a mechanism which is thread-independent to make sure that main memory does not starve the DMA engine.

Each DMA engine has a configuration register which controls how this arbitration works:

**Table 24: DMA configuration register**
<table>
  <thead>
    <tr>
      <th>15:14</th>
      <th>(In RX DMA configuration register only; affects both TX and RX); Bits 15:14 reserved in TX DMA register.<br>Main memory DMA conflict resultion mode<br>00: Alternate between TX/RX DMA priority<br>01: TX DMA has priority over RX DMA<br>10: RX DMA has priority over TX DMA</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <td></td>
      <td></td>
    </tr>
    <tr>
      <td>8:5</td>
      <td>Memory forward progress counter initial value. Set to 0x to disable memory forward progress guarantee.</td>
    </tr>
    <tr>
      <td>4:2</td>
      <td>Thread forward progress counter initial value. </td>
    </tr>
    <tr>
      <td>1:0</td>
      <td>Rate at which per-thread forward progress counters are incremented<br>00 Disabled (no forward progress guarantee)<br>01: Update once every 2 no-progress cycles<br>10: Update once every 4 no-progress cycles<br>11: Update once every 8 no-progress cycles</td>
    </tr>
  </tbody>
</table>

For per-thread forward progress, there is a global 3-bit counter.  This counter increments only on cycles where there is a DMA arbitration which results in a new request.  Cycles when there are no requests, or the engine is unable to make a new request because of lack of resources are not counted.

Each thread has its own 3-bit counter.  This thread is initialized to “Thread forward progress initial value” from the configuration register both initially and whenever the thread wins arbitration and advances.  On cycles where there is a request, but another thread wins arbitration, the per-thread counter is incremented according to the mode in bits 1:0 of the configuration register.  Once the counter reaches 7, it will no longer increment and the thread is boosted to high priority.

The DMA engine has a separate counter used to guarantee forward progress for memory requests.  This register is reset to the value in bits 8:5 of the configuration register both initially and whenever a DMA request to main memory is completed.  It is cremented whenever there is a request to main memory which is not yet completed.  Once the counter reaches 0, it will signal the memory to boost the DMA engine’s priority.  When this signal is asserted, the memory will give highest priority to DMA and guarantee forward progress.  If both the RX and TX DMA engines simultaneously request priority, the RX DMA engine will wait one extra cycle to request priority.  After a priority boost, the counter is reset back to its initial value.  Further information on main memory arbitration can be found in the next section.

## DMA debug features

There is a DMA suspend configuration register which is intended for use by external debuggers to suspend DMA threads.  This register is part of the debug group-1 registers; write access to this register is conditionally locked from CE modification using the register lockout configuration.  See section 28.1.

**Table 24: DMA suspend configuration register**
| 15:12 | Reserved |
| --- | --- |
| 11:8 | Suspend RX DMA threads 3..0 |
| 7:4 | Reserved |
| 3:0 | Suspend TX DMA threads 3..0 |

# Main memory changes

## Main memory size increased

The main memory has increased from 48KB on Schrodinger to 60KB on Heisenberg and to 432KB on Schrodenberg.

See section 33 for information on how this affects the stack. 

## Main memory organization and arbitration

Main memory is organized into 4 logical banks.  Each logical bank has 2 physical banks.  Each physical bank can be read or written, but not both, once per cycle.  Each physical bank is 32 bits wide.  Bank mapping is as follows:

**Table 25: Main memory bank organization**
| **Address\[****3:1\]** | **Logical Bank** | **Physical bank** |
| --- | --- | --- |
| 000 | 0 | 0 |
| 001 | 1 | 1 |
| 010 | 2 | 2 |
| 011 | 3 | 3 |
| 100 | 0 | 4 |
| 101 | 1 | 5 |
| 110 | 2 | 6 |
| 111 | 3 | 7 |

Normally up to two sources and one destination of an instruction can request reads/writes of main memory.  Each of these is normally allowed to make up to four requests, one per logical bank, for a maximum of 64 bits of data, which will use only half of the physical banks.  In cases where the address is 16-word aligned and uses stride 1, requests can be made for 128 bits, which uses all physical banks.  In cases of read-read conflicts between operands, the conflict is resolved by first reading src0 and then reading src1; the processor will be stalled for one cycle.

Writes can be posted into pending buffers.  There are two pending write buffers for instructions executed on the main datapath.  Each buffer has sufficient space to hold the maximum sized 16-word write.  The memory normally gives priority to reads over writes, but will prioritize writes when both pending write buffers are in use and there is a new write in the W stage that needs a place to go.

Dot-product writes are a special case.  Each logical memory bank has a single -bit write buffer for dot product instructions.  These buffers are reserved as the dot-product passes through the W stage, but are not written until the F stage, which is normally  cycle after W

Generally non-dot-product writes can be written to memory out-of-order with respect to dot-product-writes, but not vice versa.  There is, however, a check to make sure there is no address conflict between the non-dot-product writes and the dot product writes before allowing this to happen.

Memory arbitration takes place per-physical-bank.  The basic priority is:

1. Priority-boosted DMA reads or writes (only one at a time will be boosted).  See section .
1. High-priority writes needed to free up write buffers.
1. Main datapath reads
1. Prefetch reads
1. TX DMA reads (oldest first)
1. Pending main datapath non-dot-product writes (oldest first)
1. Pending main datapath dot-product writes
1. RX DMA writes (oldest first)
1. New (W-stage) main datapath writes

The arbitration algorithm can be modified in cases where there are both TX and RX DMA requests.  There are two bits of configuration which is part of the misc config register, see section 11.  This register modifies the arbitration algorithm when there are simultaneous requests from the TX and RX DMA engines.  If it is programmed for TX DMA reads first, there is no change.  If it is programmed for RX DMA writes first, the TX DMA request will be skipped whenever there is a simultaneous pending RX DMA request and TX DMA request.  Note that this does not guarantee the RX DMA request will win arbitration since other writes are high priority.  Finally, if in balanced mode, a per-bank state bit tracks which one has priority.  This bit flips whenever there are simultaneous requests and one of the two wins arbitration.

# Fabric Adder

The Heisenberg fabric adder expands on the Schrodinger fabric adder feature set, with changes to improve the efficiency and performance of fabric sum reductions.   These new features are: 

- 2 color support.  Color 10 and color 11 can be independently configured as two separate adder channels.  Operands on both colors are buffered independently but the adder hardware resources are shared between the two colors.
- Improved bandwidth.  The adder now operates in SIMD-2 (2x16/32b, 2x32b) or SIMD-4 (4x16b).  In 32b and 32/16b modes, an upper result is generated from the upper halves of the operand wavelets, and a lower result from the lower halves of operand wavelets.  2 results are packed in a 64b wavelet per clock.  In 4x16b add or max mode, 4 16b results are generated from the corresponding 4 16b fields of each 64b operand.  4 results are packed in a 64b wavelet per clock.
- New adder and max modes.  The following modes are supported:
  - 2 x   FP32 (fabric input) + FP16 (CE) =\> FP32
  - 2 x   FP32 (fabric input) + FP32 (CE) =\> FP32
  - 4 x   FP16 (fabric input) + FP16 (CE) =\> FP16
  - 2 x   max(FP32 (fabric input), FP32 (CE)) =\> FP32
  - 4 x   max(FP16 (fabric input), FP16 (CE)) =\> FP16
  - 2 x   FP32 (fabric input) + FP16 (CE) =\> FP16
  - 2 x   FP32 (fabric input) + FP32 (CE) =\> FP16
  - 4 x   FP16 (fabric input) + FP16 (CE) =\> FP8
- Output color swapping. When color 10 output swap is enabled, its output is sent on color 9, and color 9 fabric inputs are stalled.  Likewise when color 11 swap is enabled, its output is sent on color 12 and color 12 inputs cannot be used.
- Fabric input forcing (Head-of-line mode).  Each color can be statically configured to force the fabric input operands to 0 for addition modes and -∞ for the max() modes.  When fabric input forcing is enabled, input fabric wavelets are not accepted and the CE is permitted to send control wavelets.
- CE offramp and multicast support.  The fab adder colors can send to the CE and/or multiple NSEW exit ports.

Add-mode carryover features from Schrodinger:

- 3 clock latency from fabric input to fabric output
- FP16 denormals are supported; FP32 denormals are flushed 0
- Rounding mode fixed to IEEE "round to nearest or even"

## Operation

The fabric adder is enabled on a per-color basis.  When disabled, the color operates as a normal, non-dynamic-switching color.  Normal traffic cannot be sent across a fab adder color when the color is in fab adder mode.

When fabric adder mode is enabled, the same adder mode operation is done concurrently on each lane of the 64b fabric and CE operands.  The exact lane mapping details are shown .  For example, in 2x  32b+32b mode, the upper half of the 64b fabric wavelet is added to the upper half of the 64b CE wavelet, and the same is done for the lower half operands.   The resultant 64b wavelet holding both sums is sent out the exit ports as specified by the color's traffic output mask.  Wavelets must be packed as per the table; and unused lanes padded with 0s.  

For the downcast-result modes, the results fro fab adder operations packed into 64b wavelet.   

**Table 26: Fab Adder Operand Mapping per 64b Wavelet**
<table>
  <thead>
    <tr>
      <th></th>
      <th colspan="3">Add()</th>
      <th colspan="2">Max()</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td></td>
      <td>4 x 16 Mode<br>A16 + B16 = C16</td>
      <td>2 x 16/32 Mode<br>A_32 + B16 = C32</td>
      <td>2 x 32 Mode<br>A32 + B32 = C32</td>
      <td>4 x Max Mode<br>max(A16, B16) = C16</td>
      <td>2 x Max Mode<br>max(A32, B32) = C32</td>
    </tr>
    <tr>
      <td>Src A (fabric)</td>
      <td>{A3, A2, A1, A0}</td>
      <td>{A1, A0}</td>
      <td>{A1, A0}</td>
      <td>{A3, A2, A1, A0}</td>
      <td>{A1, A0}</td>
    </tr>
    <tr>
      <td>Src B (CE)</td>
      <td>{B3, B2, B1, B0}</td>
      <td>{‒, ‒, B1, B0} (hw_cnt=2)<br><em>or </em><br>{B3, B2, B1, B0} (hw_cnt=0)<br>B2, B3 will get buffered until A2, A3 arrive</td>
      <td>{B1, B0}</td>
      <td>{B3, B2, B1, B0}</td>
      <td>{B1, B0}</td>
    </tr>
    <tr>
      <td>Result C</td>
      <td>{C3, C2, C1, C0}</td>
      <td>{C1, C0}</td>
      <td>{C1, C0}</td>
      <td>{C3, C2, C1, C0}</td>
      <td>{C1, C0}</td>
    </tr>
  </tbody>
</table>

**Table 262: Fab Adder Operand Mapping per 64b Wavelet Downcast Result modes**
<table>
  <thead>
    <tr>
      <th></th>
      <th colspan="3">Add()</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td></td>
      <td>4 x 16 Mode<br>A16 + B16 = C8</td>
      <td>2 x 16/32 Mode<br>A32 + B16 = C16</td>
      <td>2 x 32 Mode<br>A32 + B32 = C16</td>
    </tr>
    <tr>
      <td>Src A (fabric)</td>
      <td>{A3, A2, A1, A0}</td>
      <td>{A1, A0}</td>
      <td>{A1, A0}</td>
    </tr>
    <tr>
      <td>Src B (CE)</td>
      <td>{B3, B2, B1, B0}</td>
      <td>{‒, ‒, B1, B0} (hw_cnt=2)<br><em>or </em><br>{B3, B2, B1, B0} (hw_cnt=0)<br>B2, B3 will get buffered until A2, A3 arrive</td>
      <td>{B1, B0}</td>
    </tr>
    <tr>
      <td rowspan="2">Result <br>C</td>
      <td>packed: {<em>C</em><em>7</em><em>, C</em><em>6</em><em>, C</em><em>5</em><em>, C</em><em>4</em>, C3, C2, C1, C0}</td>
      <td>packed: {<em>C3, C2</em>, C1, C0}</td>
      <td>packed: {<em>C3, C2</em>, C1, C0}</td>
    </tr>
    <tr>
      <td colspan="3"></td>
    </tr>
  </tbody>
</table>

Operand wavelets are buffered in two separate queues, one for fabric-arriving operands and another for CE operands.  There is no ordering requirement as to which operand must come first; the sums will be calculated when all necessary operand wavelets are available at the head of their respective queues.  It is software's responsibility to pack the operands appropriately into the operand wavelets.  

To facilitate sum reduction across a chain of tiles, two new features can be used. "Head of line" mode can be set on the first tile to force the chain's initial fabric operands to 0 (or -∞ if in max() mode).  And on the tail tile, "Output color swap" can be set so that the output sums will be hairpin-turned back across the chain on the swapped color.  To configure a fab adder color in output-color-swap mode (e.g., color 10 swapped to color  9):

- Set the color 10 output color swap enable reg
- Set the color 10  input\_traffic sel reg to accept operands from the desired NSEW input port
- Set  the color 10 output traffic map reg to the desired exit ports (N, S, E, W and/or CE) of the swapped color
- Set the color 9 input traffic sel reg to "disabled"
- Set the color 9 output traffic map reg to 0
- Configure a color 9 CE input queue if CE offramp is desired

Output color swap from color 11 to color 12 is configured similarly. 

In fabric adder mode with the "head of line" feature disabled, control wavelets from the CE are not permitted, and control wavelets arriving on the NSEW fabric ports pass through the fabric without modification and are sent out the same exit port(s) as sum results.  Control wavelets are always forwarded in the order received relative to other fabric operand wavelets.  A received teardown will stall all NSEW ports, but the CE onramp will not be stalled until all fabric wavelets ahead of the teardown and the teardown wavelet itself have been sent out the fabric exit port.  Teardowns trigger task 29 as they leave the exit port.  

In fabric adder mode with the "head of line" feature enabled, control wavelets from the CE are permitted in addition to the CE operands, but no fabric wavelets are accepted.  To enter this mode, all fabric and CE inputs must be disabled and the fabric buffer depths must be 0 (empty).  To exit, the CE buffer depth must be 0.

Sideband advance and reset are not supported from either the fabric or CE ports when fabric adder mode is enabled. 

Enhanced-mode and TTL-checking are supported.  

CE filtering (except WTT) is supported the same as standard colors.

Self-stall performance counting is not supported in fabric adder mode.  

SNaN operands always set the *invld* flag.  QNaN operands will set *invld* unless the fcmp\_quiet configuration bit is 1. 

Unlike adds, denormal max() operands are not flushed to zero.  

## Fabric Adder Number Format

Fp16 operands can be configured to have an exponent size of 5b, 6b, or 8b, and a variable bias of 1-30 (5b mode) or 1-62 (6b mode).  8b exponent mode has a fixed bias of 127.

Operations occur with the following stipulations:

- fp16 denormal operands are permitted in add-mode
- fp32 (fabric, CE) denormal operands are always flushed to zero except in max() mode
- fp16 output sum denormals are returned as denormals
- fp32 output sum denormals are always flushed to zero
- Addition operations with an operand of NaN, or a result of NaN, will return a positive QNaN (sign of 0, mantissa ).  SNaNs are not generated
- Max operations with a NaN operand will return the other operand.  If both are NaN, the CE operand is returned.
- The invalid flag is set when an operand is SNaN
- The invalid flag is also set when +inf is added to -inf.   The result is a positive QNaN
- Rounding mode is fixed at IEEE round to nearest or even

## Fabric Adder Configuration

Fabric Adder has the following four registers: 

**Table 26: Color 10 Fabric Adder Mode Configuration**
<table>
  <thead>
    <tr>
      <th>15</th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>14</td>
      <td>QNaN quiet<br>1 - Do not set the invld flag when the add or max operations have QNaN operands<br>0 - Set the invld flag when the add or max operations have QNaN operands</td>
    </tr>
    <tr>
      <td>13</td>
      <td>Output color swap<br>1 - Output wavelets are sent on color 9<br>0 - Output wavelets are sent on color 10 </td>
    </tr>
    <tr>
      <td>12</td>
      <td>Force fabric operand (Head-of-line mode)<br>1 - Force fabric inputs to &#x27;0&#x27; in add mode, or -∞ in max() mode <br>0 - normal input mode</td>
    </tr>
    <tr>
      <td>11:6</td>
      <td>FP16 Operand Exponent Bias<br>1-30 (in 5b mode)<br>1-62 (in 6b mode)<br>Unused in 8b mode (bias is fixed at 127)</td>
    </tr>
    <tr>
      <td>5:4</td>
      <td>FP16 Operand Exponent Size<br>00 - 5b<br>01 - 6b<br>10 - Reserved<br>11 - 8b</td>
    </tr>
    <tr>
      <td>3:1</td>
      <td>Operation Mode<br>0 - 2x  fp32 + fp16<br>1 - 2x  fp32 + fp32<br>2 - 2x  max(fp32, fp32)<br>3 - 4x fp16 + fp16<br>4 - 4x max(fp16, fp16)<br>5 - 2x  fp32 + fp16 = fp16<br>6 - 2x  fp32 + fp32 = fp16<br>7 - 4x fp16 + fp16 = fp8</td>
    </tr>
    <tr>
      <td>0</td>
      <td>Fabric Adder Enable <br>1 - Color 10 functions as fabric adder<br>0 – Color 10 functions normally</td>
    </tr>
  </tbody>
</table>

**26**
|  |  |
| --- | --- |
|  |  |

**Table 26: Color 11 Fabric Adder Mode Configuration**
<table>
  <thead>
    <tr>
      <th>15</th>
      <th></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>14</td>
      <td>QNaN quiet<br>1 - Do not set the invld flag when the add or max operations have QNaN operands<br>0 - Set the invld flag when the add or max operations have QNaN operands </td>
    </tr>
    <tr>
      <td>13</td>
      <td>Output color swap<br>1 - Output wavelets are sent on color 12<br>0 - Output wavelets are sent on color 11 </td>
    </tr>
    <tr>
      <td>12</td>
      <td>Force fabric operand (Head-of-line mode)<br>1 - Force fabric inputs to &#x27;0&#x27; in add mode, or -∞  in max() mode <br>0 - normal input mode</td>
    </tr>
    <tr>
      <td>11:6</td>
      <td>FP16 Operand Exponent Bias<br>1-30 (in 5b mode)<br>1-62 (in 6b mode)<br>Unused in 8b mode (bias is fixed at 127)</td>
    </tr>
    <tr>
      <td>5:4</td>
      <td>FP16 Operand Exponent Size<br>00 - 5b<br>01 - 6b<br>10 - Reserved<br>11 - 8b</td>
    </tr>
    <tr>
      <td>3:1</td>
      <td>Operation Mode<br>0 - 2x  fp32 + fp16<br>1 - 2x  fp32 + fp32<br>2 - 2x  max(fp32, fp32)<br>3 - 4x fp16 + fp16<br>4 - 4x max(fp16, fp16)<br>5 - 2x  fp32 + fp16 = fp16<br>6 - 2x  fp32 + fp32 = fp16<br>7 - 4x fp16 + fp16 = fp8</td>
    </tr>
    <tr>
      <td>0</td>
      <td>Fabric Adder Enable <br>1 - Color 11 functions as fabric adder<br>0 – Color 11 functions normally</td>
    </tr>
  </tbody>
</table>

**26**
|  |  |
| --- | --- |
|  |  |

**Table 26: Color 10 Fabric Adder Status  (still TBD)**
| 15:6 | Reserved |  |
| --- | --- | --- |
| 5 | Adder pipeline stage valid | Valid operands exist in the adder pipestage.  Read-only |
| 4:3 | CE buffer valid depth | Depth of the 2-deep CE buffer.  Read-only, value = 0, 1, 2 |
| 2 | Invalid Flag | An invalid addition was performed.   Write '1' to clear |
| 1 | Overflow Flag | An addition generated an overflow.  Write '1' to clear |
| 0 | Underflow Flag | An addition generated an underflow.  Write '1' to clear |

**Table 26: Color 11 Fabric Adder Status  (still TBD)**
| 15:6 | Reserved |  |
| --- | --- | --- |
| 5 | Adder pipeline stage valid | Valid operands exist in the adder pipestage.  Read-only |
| 4:3 | CE buffer valid depth | Depth of the 2-deep CE buffer.  Read-only, value = 0, 1, 2 |
| 2 | Invalid Flag | An invalid addition was performed.   Write '1' to clear |
| 1 | Overflow Flag | An addition generated an overflow.  Write '1' to clear |
| 0 | Underflow Flag | An addition generated an underflow.  Write '1' to clear |

# Thread arbitration changes

On prior architectures, there were five thread priority levels, from Highest to lowest:

- Main thread 3; microthread 2
- Main thread 2
- Main thread 1; microthread 1
- Main thread 0
- Microthread 0.  Also used by both main and microthreads when running at low-priority because full-width SIMD operation is not possible.

On Heisenberg, these are consolidated into four priorities:

- Main thread 3; microthread 2
- Main thread 2
- Main thread 1; microthread 1
- Main thread 0; Microthread 0.  Also used by both main and microthreads when running at low-priority because full-width SIMD operation is not possible.

Additionally, configuration options have been added to guarantee forward progress of low priority threads.  Each thread has a 3-bit counter.  Whenever the thread becomes ready, it is initialized from a configuration register; there is one register for the main thread and another shared by all microthreads.  This counter ticks upwards at a programmable rate, with the fastest being once every 2 cycles and the slowest once every 8 cycles; the rate is shared by all threads.  Once the counter reaches 7, the thread is boosted to high priority until it gets a turn to run.  Configuration is in misc config register 1, defined in section 11.

# Configuration registers

## Register lockout

Configuration writes can originate from three places:

- High-level configuration interface, from the system controller
- High-level configuration interface, originating from ethernet
- Microcode on the local CE.

Each high-level configuration transaction has a 3-bit routing ID that can be used to identify whether the originator was ethernet or the system controller.  A 3-bit configuration register which resides in the register-lockout control register identifies the minimum route ID used by ethernet.  All route IDs less than that are considered to be from the system controller, and all route IDs greater or equal to that are considered to be from ethernet.

The following registers are **always** locked out from modification by the CE and from high-level config routes originating from ethernet.

- Configuration lockout configuration register
- Fabric configuration chain map A
- Fabric configuration chain map B
- RAM timing control registers
- BIST control register

A JTAG lockout is used to prevent accidental overwrites of critical registers by the system configuration interface. Once configuration is complete, the JTAG lock should be enabled, and the set of registers listed above will be locked from modification by any source.

The following are **always** locked out from modification by the CE:

- Configuration Broadcast control register
- Soft reset

The soft reset register is **always** locked out from modification by ethernet-source high-level config transactions.

Additional register locking control is programmable via the configuration register lockout configuration register.  This should be set according to the system policy before applying the JTAG lock.  Fields new to Heisenberg are marked in green.

**Table 28: Configuration lockout configuration register**
<table>
  <thead>
    <tr>
      <th>15:13</th>
      <th>Minimum ethernet route ID.  Transactions arriving on the high-level config interface can originate from the system controller or from ethernet.  Each transaction has a 3-bit route ID.  If the route ID is greater or equal to the value of these 3 bits, then the transaction belongs to a route used by ethernet; if not it originated from a route used by the system controller.</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>12:11</td>
      <td>Reserved</td>
    </tr>
    <tr>
      <td>10</td>
      <td>Lockout CE writes to the debug group-2 registers<br>Exception mask<br>Interrupt mask</td>
    </tr>
    <tr>
      <td>9</td>
      <td>Lockout system configuration interface writes on ethernet-owned routes to the debug group-1 registers<br>Processor Control Register<br>Processor Status Register<br>Microthread breakpoint control register<br>Microthread suspend register<br>DMA suspend register</td>
    </tr>
    <tr>
      <td>8</td>
      <td>Lockout system configuration interface writes on ethernet-owned routes to the power control registers </td>
    </tr>
    <tr>
      <td>7</td>
      <td>Lockout system configuration interface writes on ethernet-owned routes to the broadcast control registers affecting broadcast groups 8-11.</td>
    </tr>
    <tr>
      <td>6</td>
      <td>Lockout system configuration interface writes on ethernet-owned routes to the broadcast control registers affecting broadcast groups 12-15.</td>
    </tr>
    <tr>
      <td>5</td>
      <td>Lockout system configuration interface writes on ethernet-owned routes to the broadcast control registers affecting broadcast groups 0-7.</td>
    </tr>
    <tr>
      <td>4</td>
      <td>Lockout CE writes to the debug group-2 registers<br>Exception mask<br>Interrupt mask</td>
    </tr>
    <tr>
      <td>3</td>
      <td>Lockout CE writes to the debug group-1 registers<br>Processor Control Register<br>Processor Status Register<br>Microthread breakpoint control register<br>Microthread suspend register</td>
    </tr>
    <tr>
      <td>2 </td>
      <td>Lockout CE writes to the power control registers.</td>
    </tr>
    <tr>
      <td>1</td>
      <td>Lockout system configuration interface writes on sysctl-owned routes to the power control registers.</td>
    </tr>
    <tr>
      <td>0</td>
      <td>Lockout system configuration interface writes on sysctl-owned routes to the broadcast control registers.</td>
    </tr>
  </tbody>
</table>

# Self-modifying code

Self-modifying code or any write to main memory which writes memory which holds code to be executed by the processor must be handled with care.  With the addition of DMA to the tile, the mechanism defined for Schrodinger is no longer sufficient.  

If writing memory from a microthread or from a main pipeline instruction, the following steps must be taken after executing the instruction which performs the write:

- Execute a PFCTL instruction to flush all writes (this function of pfctl is new to Heisenberg)
- Execute a second PFCTL instruction to flush the prefetcher and icache.

If the instruction memory is written by DMA, the DMA thread must complete and cause a task activate/unblock as a side effect of completion.  Once the activate/unblock takes place, it is guaranteed that the code is written to main memory.  The unblocked/activated task must then execute a PFCTL instruction to flush the prefetcher and icache.

# Performance monitoring

Heisenberg uses the same performance counter architecture as Schrodinger.  Most of the event types supported in Schrodinger continue to be supported on Heisenberg, though a few have been deprecated.  Several new event types have been added.  The complete set of events supported by Heisenberg is covered below.  Note that the performance counter configuration register  format is not binary compatible with Schrodinger even when the functionality being monitored is the same.  Changes to Heisenberg are highlighted in orange text.

## Performance counter events

Each Performance counter has two configuration registers associated with it which select the events to be counted. Combined, these registers have the following format:

**Table 30: Performance counter configuration register format**
| 31 | Invert local event |
| --- | --- |
| 30 | Invert other event |
| 29 | Only count if other event is True |
| 28 | Enable event filtering |
| 27:26 | Reserved |
| 25:6 | Sub-event select |
| 5:0 | Event select |

The six least significant events select an event type.  Depending on the event type selected, the remaining bits in the register are used to refine the selection.  The available event types are:

**Table 30: Performance counter event types**
| 0 | Clock ticks |
| --- | --- |
| 1 | SIMD width (ops) |
| N/A | SIMD width (words) Deprecated for Heisenberg |
| N/A | Operations executed Deprecated for Heisenberg |
| N/A | Datapath utilization Deprecated for Heisenberg |
| 2 | C/D stage Pipeline stalls (All pipeline stalls were previously in a single event type; split into two for Hbg.) |
| 3 | R/E/M/X stage Pipeline stalls  |
| 4 | Task selection |
| 5 | Microthread execution |
| 6 | Microthread stalled |
| 7 | Microthread not ready |
| 8 | Input queue occupancy |
| 9 | Output queue occupancy |
| 10 | Input queue pushes |
| 11 | Output queue pushes |
| 12 | Output queue pops |
| 13 | Filter drop |
| 14 | Wavelets sent |
| 15 | Fabric wavelet received |
| 16 | Fabric stalled |
| 17 | Task wait |
| 18 | Main task suspend events |
| 19 | Main memory accesses |
| N/A | Cache memory accesses Deprecated for Heisenberg |
| 20 | Prefetch events |
| 21 | Prefetch discard events |
| 22 | Floating point events |
| 23 | Power control events |
| 24 | Fabric self-stalls |
| 25 | SIMD-32 Sparsity |
| 26 | Watchpoint |
| 27 | Branches |
| 28 | TX DMA |
| 29 | RX DMA |
| 30 | SENCD/SMERGE sparsity |
| 31 | Fabric Adder |
| 32-63 | Reserved |

Bits 31 through 28 enable various modifications to the event count.

When bit 28 is set, event filtering as described in section **Error! Reference source not found.** is enabled.

When bit 31 is set, the event polarity is negated.  If any selected events, post filter, happened, then the counter will not tick.  If no selected events, post filter, happened, then the counter will tick once.

Bits 30 and 29 allow event combinations with the other event counter.  The other event is considered to have happened if the post-filter event count for the cycle is non-zero.  Bit 30 inverts the polarity.   Bit 29 enables ANDing the two events together.  The following pseudo-code may be useful in understanding the flow:

```text
local_event_cnt = cnt(filtered_events)
local_event_true = (local_event_cnt != 0) // This is sent to the other counter’s logic
if (cfg_local_event_invert)
	local_event_cnt = (local_event_cnt == 0) ? 1 : local_event_cnt;
if (cfg_only_count_if_other_event_true) {
    // Below remote_event_true is the “local_event_true” value from the other counter.
    remote_event_and_val = remote_event_true ^ cfg_remote_event_invert
    if (!remote_event_and_val)
         local_event_cnt = 0
}
Counter += local_event_count
```

### Clock ticks

This event type enables the counter every cycle.  It can be used in conjunction with the TSC in count-non-idle-cycle mode to get a ratio of active to idle cycles.

### SIMD width (operations)

Bits 14:5 of the configuration register are defined as follows:

**Table 30: SIMD-width (operations) performance counter configuration register format**
| 6 | SIMD-1 operations |
| --- | --- |
| 7 | SIMD-2 operations |
| 8 | SIMD-3 operations |
| 9 | SIMD-4 operations |
| 10 | SIMD-5 operations |
| 11 | SIMD-6 operations |
| 12 | SIMD-7 operations |
| 13 | SIMD-8 operations |
| 14 | SIMD-9 operations |
| 15 | SIMD-10 operations |
| 16 | SIMD-11 operations |
| 17 | SIMD-12 operations |
| 18 | SIMD-13 operations |
| 19 | SIMD-14 operations |
| 20 | SIMD-15 operations |
| 21 | SIMD-16 operations |
| 22 | SIMD-0 operations (vector predicate operation with all flags 0) |
| 23 | Execution idle or stalled.  Cannot be filtered because there is generally no operation in the pipeline to perform a filter match. |

In this mode, the counter tracks the number of cycles in which the specified SIMD-width is executed.  SIMD width is measured in operations and a 16-bit operation counts the same as a 32-bit operation.  The SIMD width (words) event type can be used to count in terms of 16-bit operand-width instead.

Any number of the bits can be set, but all events are mutually exclusive so the counter can only tick once per cycle.  This event type can be used, for example, to count the number of cycles which execute SIMD 4 by setting only bit 9, or could be used to count number of cycles that execute at least SIMD 4 by setting bits 9 through 21.

SIMD-32 operations are counted for the first dimension.  8x4 mode will only count up to SIMD-8, though the actual number of ops executed is 4 times what is recorded.  Similarly, 16x2 and 16x4 mode only count up to SIMD-16 though the actual number of operations will by 2x or 4x, respectively, what is recorded.

### SIMD width (words)

This feature is deprecated on Heisenberg.

### Operations executed

This feature is deprecated on Heisenberg.

### Datapath utilization

This feature is deprecated on Heisenberg.

### Pipeline stalls, stage C and D

This event type is one of two that counts pipeline stalls; this one focuses on C and D stage stalls.  Stall types are selected using bits 23:6 of the register as defined in the table below.  Any number of bits can be selected, but the counter will tick a maximum of once/cycle even if multiple stalls are simultaneously active.

**Table 30: Performance counter pipeline stalls configuration register format**
| 6 | VFLAG read interlock stall |
| --- | --- |
| 7 | SP read interlock stall |
| 8 | DSR write-write conflict stall |
| 9 | Index register (R4) read stall |
| 10 | Load indirect address read (R6 or R7) stall |
| 11 | DSR read interlock stall |
| 12 | (non-jump) Scalar conditional operation predicate stall |
| 13 | Block/unblock/activate stall |
| 14 | Conditional branch stall |
| 15 | Stalls for FIFO words-required updates when an operation which is conditionally killed, but needs to wait for other words-required updates to complete first.  This should be extremely rare.  |
| 16 | Stalls for  src1 FIFO term-on-empty, fault-on-empty, or jump-on-empty when there are delayed pushes in the pipeline. |
| 17 | Stalls for DMA termination or BLK instructions when there are DMA ACTVT or UBLK instructions or DSR side effects in the pipeline. |
| 18 | Stalls from waiting for delayed pushes with unconditional activate side effects to complete before writing a destination DSR using CPDS or CPDSA instructions |
| 19 | Stalls from conflicts with RX DMA engine for input queue reads  |
| 20 | Main memory read/read conflict stall On Schrodinger, this stall type and the next were combined. |
| 21 | Dcache read/read conflict stall |
| 22 | Main memory read/write conflict stall |
| 23 | Configuration Read/write conflict stall |
| 24 | Stalls from conditional config reads with an unresolved predicate where the read may have side effects (e.g. clear-on-read).  This should be very rare. |

### Pipeline stalls, R, E, M, X, and W stages

This event type is one of two that counts pipeline stalls; this one focuses on R, E, M, X, and W stage stalls.  Stall types are selected using bits 18:6 of the register as defined in the table below.  Any number of bits can be selected, but the counter will tick a maximum of once/cycle even if multiple stalls are simultaneously active.

**Table 30: Performance counter pipeline stalls configuration register format**
| 6 | Register indirect store address read (R6 or R7) stall |
| --- | --- |
| 7 | R stage interlock stall for memory or GPR operands; does not include stalls for long memory bypass |
| 8 | R stage interlock stall for long memory bypass. |
| 9 | Stall from writing the FPCW with an instruction other than a simple MOV or LD |
| 10 | Stalls for DMA termination or BLK instructions with non-immediate operands when there are DMA ACTVT or UBLK instructions or DSR side effects in the pipeline. |
| 11 | Stalls from waiting for delayed pushes to complete before writing a destination DSR using a memory mapped write or DSR load instruction |
| 12 |  |
| 13 | Stall for conflict between main pipeline and DMA engine for access to output queues. |
| 14 | Stalls incurred from non-overwriting FP exception mode. |
| 15 | Stalls from W stage pushes to DMA FIFOs when the pending write FIFO is full. |
| 16 | W stage DMA activate/unblock stall waiting for all pending main datapath writes to drain |
| 17 | Main memory Write-after-write stall due to conflict between an older, incomplete, dot product write and a new non-dot-product write, or because a new dot-product is received with the dot product write buffer already occupied |
| 18 | Stalls from main memory pending write buffers being full. |

### Task select

This event counts the number of times a task is executed.  Bits 14:5 of the event configuration register encode the task ID as shown below.

**Table 30: Performance counter task select register format**
<table>
  <thead>
    <tr>
      <th>11:6</th>
      <th>Task ID.  If the alternate ID bit is zero, this is the task color.  If the alternate ID bit is one, this is the wavelet index, bits 5:0, or, for alternate task picks from a rotating task selector, this field should<br> be zero.  If the alternate ID bit is one, for control wavelets, this is the wavelet index bits 5:0; for alternate task picks from a rotating task selector, this field should be zero; for alternate task picks in task customization mode, this should be the alternate task number.</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>12</td>
      <td>Alternate ID.  Set to 1 for control-wavelet-initiated tasks, or to select the alternate task from a rotating task selector, or to choose one of the ctrl tasks in task customization mode.</td>
    </tr>
    <tr>
      <td>15:13</td>
      <td>Color[2:0].  Three lsbs of task color.  This is used to differentiate overlapping control entrypoints.  Note that if “alternate id” is 0, this must always be the same as bits 7:5.</td>
    </tr>
  </tbody>
</table>

### Microthread execution

This event counts the number of cycles used for microthread execution.  Bits 16:5 define which microthread IDs cause the counter to tick:

**Table 30: Performance counter microthread execution register format**
| 6 | Microthread 0 |
| --- | --- |
| 7 | Microthread 1 |
| 8 | Microthread 2 |
| 9 | Microthread 3 |
| 10 | Microthread 4 |
| 11 | Microthread 5 |
| 12 | Microthread 6 |
| 13 | Microthread 7 |
| 14 | Microthread 8 |
| 15 | Microthread 9 |
| 16 | Microthread 10 |
| 17 | Microthread 11 |

### Microthread stalled

This event counts the number of cycles that a microthread is ready but is not selected for execution.  Bits 9:6 of the event counter configuration register select the thread to monitor.  If the thread ID is 0xf, the counter ticks if **any** thread is stalled. These events can be filtered.

### Microthread not ready

This event counts the number of cycles that a microthread is valid but is unable to execute because one or more operands are not ready.  Microthread selection mask is in bits 17:6 of the event configuration register. If multiple microthreads are selected, the counter will tick once for each selected microthread which is not ready.  For example, if both microthread 3 and 4 are selected and both are not ready, the counter ticks twice. 

Bits 21:18 define which causes of unreadiness to consider.  At least one of the four must be selected for any events to be counted.  Regardless of the number of simultaneous causes of unreadiness for a given microthread, there will be only one counter tick per cycle per microthread.

**Table 30: Performance counter microthread-not-ready register format.**
| 6 | Microthread 0 |
| --- | --- |
| 7 | Microthread 1 |
| 8 | Microthread 2 |
| 9 | Microthread 3 |
| 10 | Microthread 4 |
| 11 | Microthread 5 |
| 12 | Microthread 6 |
| 13 | Microthread 7 |
| 14 | Microthread 8 |
| 15 | Microthread 9 |
| 16 | Microthread 10 |
| 17 | Microthread 11 |
| 18 | Not ready because of source fabric vector |
| 19 | Not ready because of destination fabric vector |
| 20 | Not ready because of source FIFO |
| 21 | Not ready because of destination FIFO. |

### Input queue occupancy

This event counts the number of cycles that the fabric input queue depth is above or below a programmable threshold.  The threshold used for comparison is in the input queue depth threshold register. **Unlike ****Einstein/Fenyman, but like Schrodinger****, there is only a single threshold register, not one per performance counter.  **Depth is measured in 16-bit half-wavelets. Bits 14:6 of the event counter configuration register select the queue(s) and measurement to be made:

**Table 30: Performance counter input queue occupancy register format**
<table>
  <thead>
    <tr>
      <th>6</th>
      <th>Input Queue 0</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>7</td>
      <td>Input Queue 1</td>
    </tr>
    <tr>
      <td>8</td>
      <td>Input Queue 2</td>
    </tr>
    <tr>
      <td>9</td>
      <td>Input Queue 3</td>
    </tr>
    <tr>
      <td>10</td>
      <td>Input Queue 4</td>
    </tr>
    <tr>
      <td>11</td>
      <td>Input Queue 5</td>
    </tr>
    <tr>
      <td>12</td>
      <td>Input Queue 6</td>
    </tr>
    <tr>
      <td>13</td>
      <td>Input Queue 7</td>
    </tr>
    <tr>
      <td>14</td>
      <td>0: count cycles where depth &gt;= threshold <br>1: Count cycles where depth &lt; threshold</td>
    </tr>
  </tbody>
</table>

If multiple input queues are selected, the counter will tick once per cycle for each selected queue which meets the defined criteria.

### Output queue occupancy

This event counts the number of cycles that the fabric output queue remaining capacity is above or below a programmable threshold.  **Note: Unlike input queue occupancy, this event is based on remaining capacity, not depth.   **The threshold used for comparison is taken from the output queue depth threshold register. **Unlike ****Einstein/Feynman, but like Schrodinger****, there is only a single threshold register, not one per performance counter.  **Remaining capacity is measured in 16-bit half-wavelets. Bits 13:6 of the event counter configuration register select the queue(s) and measurement to be made:

**Table 30: Performance counter output queue occupancy register format**
<table>
  <thead>
    <tr>
      <th>6</th>
      <th>Output Queue 0</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>7</td>
      <td>Output Queue 1</td>
    </tr>
    <tr>
      <td>8</td>
      <td>Output Queue 2</td>
    </tr>
    <tr>
      <td>9</td>
      <td>Output Queue 3</td>
    </tr>
    <tr>
      <td>10</td>
      <td>Output Queue 4</td>
    </tr>
    <tr>
      <td>11</td>
      <td>Output Queue 5</td>
    </tr>
    <tr>
      <td>12</td>
      <td>Output Queue 6</td>
    </tr>
    <tr>
      <td>13</td>
      <td>Output Queue 7</td>
    </tr>
    <tr>
      <td>14</td>
      <td>0: count cycles where remaining capacity &lt;= threshold <br>1: Count cycles where remaining capacity &gt; threshold</td>
    </tr>
  </tbody>
</table>

If multiple input queues are selected, the counter will tick once per cycle for each selected queue which meets the defined criteria.

### Input queue pushes

This event type counts half-wavelets pushed to input queues. A double-wavelet push will cause the counter to tick 4 times. Bits 13:6 of the event configuration register select which queue(s) to count.  Multiple queues can be selected.

**Table 30: Performance counter input queue push count register format**
| 6 | Input Queue 0 |
| --- | --- |
| 7 | Input Queue 1 |
| 8 | Input Queue 2 |
| 9 | Input Queue 3 |
| 10 | Input Queue 4 |
| 11 | Input Queue 5 |
| 12 | Input Queue 6 |
| 13 | Input Queue 7 |

### Output queue pushes

This event type counts half-wavelets pushed to an output queue.  A push of a double wavelet will cause the counter to tick four times. Bits 13:6 of the event configuration register select which queue(s) to count.  Multiple queues can be selected; in this case the counter will be the sum of the number of half wavelets pushed to all selected queues.

**Table 30: Performance counter output queue pushes register format**
| 6 | Output Queue 0 |
| --- | --- |
| 7 | Output Queue 1 |
| 8 | Output Queue 2 |
| 9 | Output Queue 3 |
| 10 | Output Queue 4 |
| 11 | Output Queue 5 |
| 12 | Output Queue 6 |
| 13 | Output Queue 7 |

### Onramp wavelet count

This event type counts wavelets sent to the CE from the specified output queues.  It can be configured to count data wavelets of size 1, 2, 3, or 4 half-wavelets, and/or control wavelets.  The counter will tick only once per cycle regardless of the number of half wavelets sent.  To get the total number of half-wavelets the “output queue pushes” event is more useful.

In cases where a transmit state machine is being used for dense to sparse conversion, this counts half-wavelets actually sent, and not necessarily how many wavelets were popped from the queue.

In cases where there is a sb-adv/sb-rst which is converted to a control wavelet, this will count the converted wavelet even though no actual wavelet is popped from the queue.

**Table 30: Performance counter events for Onramp wavelet count**
| 6 | Output Queue 0 |
| --- | --- |
| 7 | Output Queue 1 |
| 8 | Output Queue 2 |
| 9 | Output Queue 3 |
| 10 | Output Queue 4 |
| 11 | Output Queue 5 |
| 12 | Output Queue 6 |
| 13 | Output Queue 7 |
| 14 | One half-wavelet sent |
| 15 | Two half-wavelets sent, non-control |
| 16 | Three half-wavelets sent |
| 17 | Four half-wavelets sent |
| 18 | Control wavelet sent |
| 19 | Zero half wavelets sent.  This can happen when a TX state machine wins arbitration but does not send any data. |

### Filter drops

This event type counts the number of half-wavelets dropped by filters.  A full wavelet dropped ticks the counter four times. Bits 11:6 of the event configuration register select which filters to monitor.  If multiple selected filters cause a drop, the drop is counted only once. 

Note that counter filter and range filter drops are counted in different cycles, so if there is a mixture of counter and range filters selected for counting, some of the drops may be double-counted if both a range- and counter-filter signal a drop for the same wavelet.

**Table 30: Performance counter filter drops register format**
| 6 | Count drops from filter 0 |
| --- | --- |
| 7 | Count drops from filter 1 |
| 8 | Count drops from filter 2 |
| 9 | Count drops from filter 3 |
| 10 | Count drops from filter 4 |
| 11 | Count drops from filter 5 |

### Wavelets sent

This event type counts total number of wavelets sent on the selected router ports.  The counter can tick up to five times a cycle if all five ports are selected for counting.  Bits 10:6 of the event configuration register select which ports are enabled for counting.

**Table 30: Performance counter wavelets sent register format**
| 6 | Count wavelets sent to North |
| --- | --- |
| 7 | Count wavelets sent to South |
| 8 | Count wavelets sent to East |
| 9 | Count wavelets sent to West |
| 10 | Count wavelets sent to offramp. |

### Wavelets received

This event counts the number of wavelets received on either a specific color or on all colors.  However, when all colors is selected, the counter ticks only a maximum of once per cycle so cycles with multiple arriving wavelets only tick the counter once.  Bits 10:6 of the event configuration register select the color to count.  Set to 31 to count all colors.

### Fabric stalled

This event counts the number of cycles that a specific color buffer, or any color buffer in the fabric has data to send but is unable to do so.  If a buffer has multiple egress ports programmed, it is considered stalled if any of the requested output directions cannot be sent to.  Bits 10:6 of the event configuration register select the color to count.  Set to 31 to count all colors.  If all colors are selected, the counter will tick a maximum of one time per cycle even if multiple colors are stalled.

### Task wait

This event type counts the number of cycles a selected task color waits before being picked by the task picker.  Bits 10:6 of the event configuration register are used to select the task color.

### Main thread suspend

This event type counts events related to main thread suspension.

**Table 30: Performance counter main thread suspend register format**
| 6 | Main thread preempt.  Counts the number of times the main thread task which could have continued execution is preempted by a microthread. |
| --- | --- |
| 7 | Main thread suspended because source fabric vector operand is not ready. |
| 8 | Main thread suspended because destination fabric vector operand is not ready. |
| 9 | Main thread suspended because source FIFO operand is not ready. |
| 10 | Main thread suspended because destination FIFO operand is not ready. |

### Main memory accesses

This event type counts read and/or write accesses to the main memory.  Counting can be enabled per bank, and each bank accessed causes the counter to tick once.  A bank is 32 bits wide, and a halfword access to the bank is counted the same as a full 32-bit access.  Bits 15:8 of the event configuration register select which banks to count and whether reads or writes are counted.

**Table 30: Performance counter main memory accesses register format**
| 6 | Count reads |
| --- | --- |
| 7 | Count writes |
| 8 | Enable count for bank 0 |
| 9 | Enable count for bank 1 |
| 10 | Enable count for bank 2 |
| 11 | Enable count for bank 3 |
| 12 | Enable count for bank 4 |
| 13 | Enable count for bank 5 |
| 14 | Enable count for bank 6 |
| 15 | Enable count for bank 7 |

### Cache memory accesses

This event is deprecated on Heisenberg.

### Prefetch events

Bits 11:6 of the counter event type configuration register are used to select one or more event types.  All enabled events are added together.  Event types are as follows:

**Table 30: Performance counter prefetch events register format**
<table>
  <thead>
    <tr>
      <th>6</th>
      <th>Stall because prefetch buffer is invalid.  This effectively counts stalls because of conflicts between prefetch and normal read/write.  The counter does not tick unless the empty buffer causes a pipeline bubble.  In many cases, a long-running vector instruction can keep the machine busy even when prefetch is stalled for one cycle.  The counter will not tick because of a single cycle delay due to cache miss at start of task or at the target of a branch except for unconditional direct branches and JV taken branches.</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>7</td>
      <td>Speculative task flush.  This counts prefetch buffer flushes because a task was speculatively picked but then had to be flushed because a later event made the task ineligible for execution</td>
    </tr>
    <tr>
      <td>8</td>
      <td>Branch flush.  Counts the number of times the prefetcher has to be flushed because of branches.  This can include:<br>Conditional branches which are taken<br>End of Single step branch<br>FIFO empty/full jump<br>JV not taken (end of vector step loop)</td>
    </tr>
    <tr>
      <td>9</td>
      <td>Instruction cache misses.  This will count all prefetch requests which miss the cache.  The count will include speculative prefetches which are flushed for any reason</td>
    </tr>
    <tr>
      <td>10</td>
      <td>Instruction cache hits.  This will count all prefetch requests which hit the cache.  The count will include speculative prefetches which are flushed for any reason</td>
    </tr>
    <tr>
      <td>11</td>
      <td>Main memory prefetch reads.  This will count the number of instructions read for the prefetcher by main memory.  It will include instructions read speculatively but discarded for any rea<br>son. </td>
    </tr>
    <tr>
      <td>12</td>
      <td>Same as bit 5, but the counter will tick if a cache miss at start of task or target of branch causes an additional delay.</td>
    </tr>
  </tbody>
</table>

### Prefetch discards

This event type is used to count the number of prefetch reads discarded for various reasons.  Bits 8:6 of the config register define which types of discarded reads to count:

**Table 30: Performance counter prefetch discards register format**
| 6 | Late discards.  These are instructions which have completed read and are discarded before writing to the cache. |
| --- | --- |
| 7 | Main memory reads that take place, but the request is cancelled in the same cycle where the read request takes place. |
| 8 | Main memory reads that take place, but the request is cancelled because of a cache hit.  This is a subset of the prior event type.  |

### Floating point Events

This event counts floating point overflow events.  If multiple underflow/overflow events happen in a single cycle, only one is counted. Bits 7:6 of the config register select which events are counted.

**Table 30: Floating point events**
| 6 | Floating point overflows |
| --- | --- |
| 7 | Floating point underflows |

### Power events

This event type counts various power control events.  Bits 14:6 of the event configuration register defines what is counted as follows:

**Table 30: Performance counter power events register format**
| 6 | Count excess memory access used to waste power.  Up to eight excess accesses per cycle can be recorded |
| --- | --- |
| 7 | Count power credits wasted by shunts.  Up to 7 per cycle an be recorded. |
| 8 | Count cycles where the tile is throttled by the power control logic.  Filtering of this event counts cycles uses the C pipeline stage . |
| 9 | Thermal throttle cycles |
| 10 | Glitch-detect throttle cycles |
| 11 | Droopy throttle cycles |
| 12 | External overtempt throttle cycles |
| 13 | Glitch detector power waste events |
| 14 | Droopy power waste events |

### Fabric switch self-stalls

This event counts the number of cycles that a specific color buffer, or any color buffer in the fabric has data to send but is unable to do so because of a self-stall after sending a potential input switching or teardown command.  Bits 10:6 of the event configuration register select the color to count.  Set to 31 to count all colors.  If all colors are selected, the counter will tick a maximum of one time per cycle even if multiple colors are stalled.

### SIMD-32 sparsity

New to Heisenberg. This event type allows measurement of how much sparsity of the src2 operand effects execution of SIMD-32 instructions.

**Table 30: Performance counter events for SIMD-32 sparsity**
| 6 | Enable counting for 16x4 mode operations |
| --- | --- |
| 7 | Enable counting for 16x2 mode operations |
| 8 | Enable counting for8x4 mode operations |
| 9 | No operations killed |
| 10 | 1 operation killed |
| 11 | 2 operations killed |
| 12 | 3 operations killed |
| 13 | 4 operations killed |
| 14 | Early termination of instruction because all src2 values are zero |
| 15 | Sparsity allowed 16x4 cycle skipping  |

### Watchpoint matches

New to Heisenberg. This event type allows counting of cycles in which a watchpoint match is detected either from the DMA engine or from the main pipeline.  In order to be useful, the watchpoint must be configured and watchpoint exceptions must be masked in the PCR.

**Table 30: Watchpoint performance counter events**
| 6 | Enable counter for main datapath watchpoint matches |
| --- | --- |
| 7 | Enable counter for DMA watchpoint matches |

### Branches

New to Heisenberg.  This event type allows counting of correctly predicted or mispredicted branches at various pipe stages.  Indirect branches can also be counted.

**Table 30: Branch performance counter events**
| 6 | Count conditional branches resolved mispredicted in the C stage |
| --- | --- |
| 7 | Count conditional branches resolved mispredicted in the D stage |
| 8 | Count conditional branches resolved mispredicted in the R stage |
| 9 | Count conditional branches resolved mispredicted in the E stage |
| 10 | Count conditional branches resolved correctly predicted in the C stage |
| 11 | Count conditional branches resolved correctly predicted in the D stage |
| 12 | Count conditional branches resolved correctly predicted in the R stage |
| 13 | Count conditional branches resolved correctly predicted in the E stage |
| 14 | Count Indirect taken branches |

### TX/RX DMA

New to Heisenberg. The TX and RX DMA event types both use the same event configuration format, shown below. Except for the “main memory priority” boost event, all of these are counted only for the threads which are enabled in the thread mask.  If multiple threads are enabled, the counter will tick only once per cycle even if an event applies to multiple threads.

**Table 30: DMA event types**
<table>
  <thead>
    <tr>
      <th>6</th>
      <th>Count requests to main memory of size 1 halfword.</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>7</td>
      <td>Count requests to main memory of size 2 halfword.</td>
    </tr>
    <tr>
      <td>8</td>
      <td>Count requests to main memory of size 3 halfword.</td>
    </tr>
    <tr>
      <td>9</td>
      <td>Count requests to main memory of size 4 halfword.</td>
    </tr>
    <tr>
      <td>10</td>
      <td>Count requests to main memory of size 5 halfword.</td>
    </tr>
    <tr>
      <td>11</td>
      <td>Count requests to main memory of size 6 halfword.</td>
    </tr>
    <tr>
      <td>12</td>
      <td>Count requests to main memory of size 7 halfword.</td>
    </tr>
    <tr>
      <td>13</td>
      <td>Count requests to main memory of size 8 halfword.</td>
    </tr>
    <tr>
      <td>14</td>
      <td>Count cycles where thread is low-priority ready and is unable to make a request</td>
    </tr>
    <tr>
      <td>15</td>
      <td>Count cycles where thread is high-priority ready and is unable to make a request</td>
    </tr>
    <tr>
      <td>16</td>
      <td>Count cycles where full DMA buffers prevented a thread from making a request</td>
    </tr>
    <tr>
      <td>17</td>
      <td>RX DMA: Count cycles where a conflict with the main datapath for input queues prevented a new request from being made.<br>TX DMA: Count cycles where data read from memory could not be pushed to the output queues because of a conflict with the main datapath.</td>
    </tr>
    <tr>
      <td>18</td>
      <td>Count cycles where a main-memory priority boost was requested for forward progress (this event is not tied to the thread mask)</td>
    </tr>
    <tr>
      <td>19</td>
      <td>Enable events for DMA thread 0</td>
    </tr>
    <tr>
      <td>20</td>
      <td>Enable events for DMA thread 1</td>
    </tr>
    <tr>
      <td>21</td>
      <td>Enable events for DMA thread 2</td>
    </tr>
    <tr>
      <td>22</td>
      <td>Enable events for DMA thread 3</td>
    </tr>
  </tbody>
</table>

### Sparse to Dense events from SENCD/SMERGE instructions

This event type can be used to measure sparsity injected by SENCD/SMERGE instructions.  The counters can either count the number of words which are skipped because they are zero, or the number of words that would be sent if nothing is skipped.  The index word is not counted at all for SMERGE instructions.  By programming one performance counter for skips and the other for eligible words, a sparsity percentage can be determined.  

The word size used is dependent on the instruction. For example, skips/eligible would count 16-bit words for SMERGE16X2, 8-bit words for SMERGE8X2, etc.  Only up to 8 words per cycle are considered.   This means that when an SENCD8X2 executes more than SIMD-4 or an SENCD8X4 executes more than SIMD-2, any words above the 8th are not counted; no other instructions can process more than 8 words per cycle.

**Table 30: Sparse to Dense instruction sparsity events**
| 6 | Count SMERGE/SENCD skipped words.  If this bit is set, only skips are counted; otherwise, total number of words pre-skip are counted. |
| --- | --- |

### Fabric adder Events

This event type counts events related to the fabric adder, as shown in the table below.

**Table 30: Fabric adder events**
| 6 | Conflicts between two fabric adder colors for adder datapath |
| --- | --- |
| 7 | Fabric adder 0 has data from fabric, waiting for CE |
| 8 | Fabric adder 1 has data from fabric, waiting for CE |
| 9 | Fabric adder 0 has data from CE, waiting for fabric |
| 10 | Fabric adder 1 has data from CE, waiting for fabric |
| 11 | Fabric adder 0 underflows.  Ticks at most once per cycle. |
| 12 | Fabric adder 1 underflows.  Ticks at most once per cycle. |

### Killed FMA Events

This event type counts FMAs that are either eligible to kill writeback, or kill writeback, because destination is the same as source and one of the multiply operands was zero.

**Table 30: FMA Kill events**
| 6 | Count FMAs whose instruction type make them eligible to be killed.  This will count in units of 16-bit words.  At least one of (count\_dcache, count\_mmem), below, must be selected. |
| --- | --- |
| 7 | Count FMAs which are actually killed because src1 or src2 is zero.  This will count in units of 16-bit words.  At least one of (count\_dcache, count\_mmem), below, must be selected. |
| 8 | Enables counter when addresses are in dcache. |
| 9 | Enables counter when addresses are in main memory. |

# FMAC power optimizations

## Early terminate when src1/src2 zero

For most of the FMA and FMS instructions, under certain conditions, when adding or subtracting zero to/from src0, the calculation can terminate early in order to save power.  When the following conditions are met, two pipeline stages of execution are skipped and there is no memory writeback:

- Feature is not disabled in the misc cfg register.
- Instruction must be an FMA or FMS instruction, and the source and destination type must be the same.  Note that this excludes FMACE and FMSE since they have src0 FP32 and destination FP19.
- Either src1 (post-swap) or src2 must be +/- 0.
- Src0/Src2 may not be swapped.
- The instruction’s destination type must be same-as-src0 if no src0/src1 swapping; it must be same-as-src1 if src0 and src1 are swapped.
- None of src0, src1, or src2 can be a nan or infinity.
- If src0 is zero, the sign of the FMA (or FMS) result must match the sign of src0.
- If src0 is subnormal, the underflow exception must be masked, and flush-to-zero mode must be disabled.
- For FMACD/FMSD only, no operand may be subnormal.

The FMAC8H\* and FMAC48H\* instructions apply this optimization independently to both operations in the pair.

## Aggressive termination when src2 is zero

There is a separate optimization that can take place if GPR src2 is zero, and is known to be zero sufficiently early. Operand read, execution and writeback of the entire instruction can be skipped.  This is allowed if all of the following conditions are met:

- Feature is not disabled in the misc config register.  There are separate configuration bits for SIMD-32 mode and non-SIMD-32 mode.
- The instruction must be an FMA or FMS instruction and the source and destination width must be the same.  (This is less restrictive than the first optimization in that it allows FMACE and FMSE).
- Src2 must be known to be zero in the “C” pipeline stage.  For SIMD-32 instructions, this optimization is applied independently for each of the operands which are packed into src2
- Src0/Src2 may not be swapped.
- The instruction’s destination type must be same-as-src0 if no src0/src1 swapping; it must be same-as-src1 if src0 and src1 are swapped.

If the following **additional** conditions are met, an instruction which would normally operate for more than one cycle can be terminated immediately without cycling through the entire vector:

- If SIMD-32, all operands packed into src2 must be zero.
- The instruction must be a normal mode instruction (no microthread or single step), and may not be vector step.
- No FIFO operands.
- No fabric operands.
- No vector predication.
- DSRs must not be in save-address mode.
- The instruction may not be fmac48h.  Codebook select updates would not happen properly if it cycles were skipped.

Note that this is a more aggressive optimization than the first and may generate results that are not identical to the results with the optimization disabled.  In particular:

- NaNs on src1 will not be propagated.
- A SNaN on src0 will not cause an invalid operation exception and will not be converted to a QNaN.
- A QNaN on src0 will be left unmodified (i.e. not converted to a default QNaN), and will not signal the invalid operation exception if the machine is configured to do so.
- An infinity on src1 will not cause a NaN result (because of the multiply of infinity by zero)
- The sign of src0 when it is zero may not be correct if the operation would have changed the sign if executed normally.
- Flush-to-zero mode will not take effect if src0 is a denormal
- An underflow exception will not be signaled if src0 is a subnormal and underflow exceptions are unmasked.
- For FMACE and FMSE, if the source is not already FP19, the destination will not be rounded to FP19
- For FMACD/FMSD, if src0 or src1 is denormal, the denormal operand exception will not be raised.
- For FMACD/FMSD, if src0 is denormal, the destination will not be flushed to zero.

Note that the optimization is qualified by the hardware being able to determine sufficiently early that the src2 operands are zero.  The timing of this is specific to the Heisenberg implementation and may change on some future implementation.  In Heisenberg, the pipeline looks like this

	F C D R E M X W

The early termination decision must be made in the C stage (This also applies for cycle skipping for SIMD-32 16x4 mode; see section 0.) Any instructions in the D, R, or E stages which modify GPRs, or potentially modify GPRs (i.e. predicated instructions with unknown predicates) will make their destination register(s) “unknown.”  Furthermore, any floating-point instruction in M or X make their destination registers “unknown”.   Any task start will make GPRs R0-R5 known immediately in the C stage.  The known/unknown properties are applied in instruction order.  For example, if there is an FP instruction in X which writes R2, but a task start in D, the task start will make the value of R2 known.

Once an instruction starts, whether the src2 GPRs are known-zero or not is re-evaluated each time the DSRs are allowed to advance.  For non-SIMD-32 mode and SIMD-32 16x2 and 8x4 modes, this effectively means every cycle.  For SIMD-32 16x4 mode, this means that if two cycles are required to complete all four rows, the known-zero qualification will not be re-evaluated in the second of the two cycles.  Even if registers become newly known-zero in the second of the cycle pair, there will be no optimizations for them in that cycle though the optimization can take place starting in the following cycle.

If all src2 registers become known-zero in the middle of an operation which has already started, it will be early-terminated at that point if it is eligible for early termination.

# Memory map

## Heisenberg

Heisenberg1-bit address  using word addressing.  Memory is mapped as follows:

**Table 32: Heisenberg memory map**
| **Address range** | **Usage** |
| --- | --- |
| 0x0000 – 0x77ff  | Main Memory (60KB) |
|  |  |
| 0x00 – 0xff  | Configuration, visible to processor (3KB) |
| 0x00 – 0xfff  |  |
|  |  |
| 0xf00 – 0xfff |  |
|  |  |

## Schrodenberg

.  Memory is mapped as follows:

**Table 32: Schrodenberg memory map**
| **Address range** | **Usage** |
| --- | --- |
|  |  |
|  |  |
|  |  |
|  |  |
|  |  |
|  |  |

# Stack changes

On both Schrodenberg and Heisenberg, the maximum SP address has been modified to be the final address in main memory for the respective architecture.

On Schrodenberg, SP is extended to 1 bits.

When used as a src1 or destination operand, both 16-bit and 32-bit operand sizes may be used for either architecture.  (Schrodinger allows only 16-bit operands).  On Heisenberg, the actual SP register is 15 bits; the upper 17 bits of a 32-bit source SP will always be zero, and any writes of bits above bit 14 are ignored.  On Schrodenberg SP is zero extended to 32 bits when used as a 32-bit source; writes above bit 1 are ignored.  When SP is used as a 16-bit src1 operand on Schrodenberg, the upper  bits are not represented.  When used as a 16-bit destination on Schrodenberg, the upper  bits of SP will always be set to 0b11.

The Stack-fault configuration register on both architectures is modified from Schrodinger as shown below.  

**Table 33: Stack Fault configuration register**
<table>
  <thead>
    <tr>
      <th>8 15</th>
      <th>Enable FP-relative checking.  When set, memory accesses using s1ds15 or dds15 are checked for stack fault.</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>7 11</td>
      <td>Use small stack limit</td>
    </tr>
    <tr>
      <td>14</td>
      <td>Reserved</td>
    </tr>
    <tr>
      <td>6:0 13:0</td>
      <td>Limit<br>If use-small-stack-limit is enabled, this <strong>must</strong> be one of the following values:<br>0x58: Minimum address is 0x5f80 end-of-main-memory - 128, (128-word stack)<br>0x5c: Minimum address is 0x5fc0 end-of-main-memory - 64 (64-word stack)<br>0x5e: Minimum address is 0x5fe0 end-of-main-memory - 32 (32-word stack)<br>0x5f: Minimum address is 0x5ff0 end-of-main-memory - 16 (16-word stack)<br>Otherwise, This value encodes minimum address [17:4] with the lower 4 bits of the address limit always zero, allowing for selection of the limit with 256 16-word granularity.<br>Limit bits 13:11 exist on Schrodenberg, but not on Heisenberg.</td>
    </tr>
  </tbody>
</table>

The SP configuration access register has been changed to use two addresses to cover all 1 bits on Schrodenberg.  On Heisenberg, the upper address word is always zero.  Note that it is expected that the configuration register is used only for debug; normal read/writes of CE through the processor can use SP as src1 or destination of most instructions.

There are a number of changes which have been made to the tile to accommodate Schrodenberg, primarily centered around the larger address space.  These changes are summarized here with pointers to more in-depth descriptions where appropriate.  

## Memory

Schrodenberg has KB (final value TBD, but unlikely to change by much) of main memory, requiring 1 address bits (memory is word-addressable, not byte-addressable.)  Heisenberg has 60KB (final value TBD)  See Section 32 for more details.

## Code execution

ode execution is limited to the lower 64KB of address space.  Instruction address arithmetic is done with 15-bit addresses, meaning that address calculation, including task-table entrypoint calculation, wraps around to zero when crossing the 64KB boundary and will never extend beyond 64KB.

## DSR modifications

See section 10.1 for detailed layout.

Fabric DSRs in operand-as-address

FIFO DSRs are modified as follows:

- The FIFO jump target register ID is relocated from the XDSR to the DSR.  It shares space with the microthread ID.
- The JC bit (single-step jump on complete) is relocated to share space with the microthread ID.
- The Unconditional activate on push/pop bit is relocated from the XDSR to the DSR.  It takes the place where the JC bit previously resided.

See Section 10.11.2 for more information.

## XDSR modifications

See section 10.1 for detailed layout. 

XDSR layout for all formats has changed to keep bitfields contiguous.

The following non-cosmetic changes are made.

FIFO XDSR (both V1 and V2) (See Section 10.11.2):

- JUMP target registers and unconditional push/pop controls relocated to DSR
- Base and limit addresses extended to 1 bits.

4-D memory XDSR (See section 10.12.2 for more details):

- Stride extended to 16 bits

## LD/ST type instructions with immediate addresses

LD/ST instructions are limited to 15 bits of address when using immediate addresses.  On Schrodenberg, this maps to the lower 64kB of main memory for all LD/ST instructions except LD16/ST16 (see below).  Other parts of the address map are not accessible. Note that LD/ST instructions support addressing types other than immediate, and there is no 64KB restriction when using these addressing types.  LD/ST instruction which are part of this document have a note about the 64KB restriction, but it applies to all LD/ST instructions even if they are only documented in the Schrodinger PRM.

LD16/ST16, when used with an immediate address, map from 0x0000 to 0x to main memory and 0x700 to 0x7fff to configuration and dcache memory. See LD16/ST16 instruction pages in sections  and  respectively.

## Address calculation using R4 indexing

When R4 is used as in index register for address calculation, the lower 1 bits of R4 are used.  Since only 16 bits of R4 can be initialized to non-zero values by wavelet-triggered tasks, this limits the index range that a WTT can use  

Note that any application which was depending on using signed-indices by taking advantage of 15-bit address wraparound will no longer function as expected.

Note that index bit 15 is now used for address calculation.  Any application which was using bit 15 of the wavelet index for some other purpose will no longer behave as expected.

Note that if transmitting wavelets using control transform, indices must be limited to 15 significant bits or fewer

See Section 10.3 for more details.

## Fabric index mode

In fabric index mode, all 16 bits of the index are used.  It is zero-extended before use.    The same notes on other uses of index bit 15 as described above also apply here.  See section 10.7.2 for more details

## Operand-as-Address mode

When using operand-as-address mode, the lower 16 bits of the address are taken from the fabric operand.  The upper three bits are taken from the fabric DSR’s extended address bits.

Note that all 16 bits of address from the wavelet are used.  Any application which depends on using bit 15 of the address for some other use will not work as expected.

See sections 10.7.2 and 10.4 for more details.

## Stack

On Schrodenberg, the stack pointer is extended to 1 bits.

SP can be used as a 32-bit source or destination operand.  This will be allowed on Heisenberg as well, though the msbs of SP are always zero on Heisenberg.

On Schrodenberg, If SP is used as a 16-bit source, it is truncated to 16 bits.  If SP is used as a 16-bit destination, it is one-extended to 1 bits.

The initial value of SP and encodings for SP limits are modified.

Two words are assigned to the SP configuration register.   On Heisenberg, the upper words is always zero.

See Section 33 for more information.

## Indirect register loads and stores

When using \[r6\] or \[r7\] as a source or destination, the lower 1 bits of R6/R7 are used as the address

## SETADDR/SETADDR32 instructions

The SETADDR instructions are limited to 15-bit immediate addresses.  When used with an immediate address, the address msbs in the DSR will be zeroed out.

SETD\*A instructions (which use assembler mnemonic SETADDR), were previously restricted to immediate source operands.  They will now accept any operand type.  In this case, the instruction mnemonic is SETADDR32; the source operand is 32 bits, and the lower bits will be written to the full -bit DSR address.  These new variants will not have the same performance benefits as the immediate source variant.  

See the SETD\*A instruction page, section , for more details.

## CPDSA instructions

CPDSA instructions will copy DSRs and/or SP  See updated instruction page in section .

## DSR address store instructions

Three new instructions, STDDSA, STS0DSA, and STS1DSA have been introduced which extract the DSR address in a natural format.  The destination can be any legal 32-bit destination.  See instruction pages in sections   and .  Opcode table in section 12.8 updated.

## DMA Descriptors

Changes to DMA descriptors are TBD at this time.  There are forthcoming changes for DMA to/from DRAM on Heisenberg.  Changes for both HBG and SBG will be made at the same time to avoid extra churn.

## QAVAIL/QDEPTH

In cases where QAVAIL/QDEPTH results would exceed 16 bits, the result is saturated to 0xffff.  Instruction pages in sections  and  have been updated.

## Watchpoints

The watchpoint address and mask are extended to 1 bits on Schrodenberg.  The corresponding configuration registers are extended to take 2 words each.  See section 23.4.

s

- 2x16 (uses 2 lanes; SIMD-32 FP16; SIMD-64 FP8)
- 4x16 (uses 4 lanes; SIMD-64 FP16; SIMD-128 FP8)
- 8x16 (uses 8 lanes; SIMD-128 FP16; SIMD-256 FP8)
- 16x8 (uses 8 lanes in split mode; SIMD-128 FP16; SIMD-256 FP8)

These mode names should be interpreted as “number of parallel dot products” x “Number of 16-bit words per dot product per cycle”.  

The 16x8 mode will generally give higher performance than 8x16 mode because the main memory bandwidth is cut in half, leaving bandwidth available for accumulator writebacks and any ongoing DMA operations.

Multilane mode is enabled by using a dot-product interleaved DSR type for src0.  The mode to use is specified in the DSR.  See Section 10.13.

When in multilane mode, the destination’s nominal size is multiplied by the number of accumulators.  For example, an FDPH instruction in 4x16 mode would have a 64-bit destination. The maximum allowable destination size is 256 bits, meaning that 16x8 mode cannot be used for instructions that writeback 32-bit results.

The resolved length of the instruction is the number of operations per-dot-product to perform.  For example, in 2x16 mode, if the resolved length is 75, there will be 75 operations for each of the two lanes for a total of 250.

A generic 4x16 mode operation used as part of a matrix multiply is shown below.  Four rows are read from the dcache of the first matrix; these are all multiplied by a single column of the second matrix, generating 4 elements for the destination matrix.  The next four elements of the overall matmul operation are calculated by advancing to the next column of the second matrix.

Multilane dot product cannot run in microthread mode single step mode.  Vector predication is not allowed.

The src0 DSR’s restrictions are defined in section 10.13.

The src1 DSR must follow the rules of SIMD-256 capable operands for all modes except 16x8.  See section 2.  For 16x8 mode, it must be a main-memory operand which is SIMD-128 capable.  The final operation of the dot product is not required to meet the SIMD-256/128 rule as long as it does not limit SIMD-width beyond what the remaining vector length would limit it to.

The destination DSR must be in main memory and must meet all requirements for the destination operand size scaled up by the number of parallel dot products.  The order in which accumulators are written corresponds to the order of data in the src0 operand.  Note that this places the destination matrix in a transpose order compared to the source matrix (and the source matrix is actually in a block-interleaved order).  There are new BTPZ instructions to help with this.

If the dcache size is insufficient to hold the full width of the source matrix, the operation will either need to use a reduced number of rows or must be split into multiple passes.  In order to maximize data reuse, it is not desirable to reload the dcache until all columns of the src1 matrix have been traversed.  A complete set of partial accumulators is written to main memory as this traversal happens.  Then, the dcache is reloaded with the next set of data.  Before each new operation, A LDACC instruction is executed to reload the accumulators from main memory from the prior pass.

**36**
|  |  |
| --- | --- |
|  |  |
|  |  |
|  |  |
