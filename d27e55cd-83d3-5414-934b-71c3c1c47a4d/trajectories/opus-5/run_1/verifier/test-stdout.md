[outcome] [workspace] derived the agent patch from /tmp/agent_workspace.tgz
[outcome] [filter] module policy: bump-allowed (pristine go.mod does not replace github.com/apache/parquet-format; go.mod may not add a replace)
[outcome] [apply] agent patch applied to the clean checkout
=== RUN   TestVariantWriteRead
--- PASS: TestVariantWriteRead (0.00s)
=== RUN   TestShreddedVariantPrimitive
--- PASS: TestShreddedVariantPrimitive (0.00s)
=== RUN   TestShreddedVariantInt
--- PASS: TestShreddedVariantInt (0.00s)
=== RUN   TestShreddedVariantObject
--- PASS: TestShreddedVariantObject (0.00s)
=== RUN   TestShreddedVariantTypeMismatchFallback
--- PASS: TestShreddedVariantTypeMismatchFallback (0.00s)
=== RUN   TestVariantSchemaEvolution
=== RUN   TestVariantSchemaEvolution/write_shredded,_read_with_extra_typed_value_columns
=== RUN   TestVariantSchemaEvolution/write_unshredded,_read_unshredded_with_different_wrapper
=== RUN   TestVariantSchemaEvolution/write_shredded,_read_unshredded_does_not_panic
--- PASS: TestVariantSchemaEvolution (0.00s)
    --- PASS: TestVariantSchemaEvolution/write_shredded,_read_with_extra_typed_value_columns (0.00s)
    --- PASS: TestVariantSchemaEvolution/write_unshredded,_read_unshredded_with_different_wrapper (0.00s)
    --- PASS: TestVariantSchemaEvolution/write_shredded,_read_unshredded_does_not_panic (0.00s)
=== RUN   TestVariantRawStructPassthrough
--- PASS: TestVariantRawStructPassthrough (0.00s)
=== RUN   TestShreddedVariantNestedObjectFallback
--- PASS: TestShreddedVariantNestedObjectFallback (0.00s)
=== RUN   TestShreddedVariantBinaryTypedValue
--- PASS: TestShreddedVariantBinaryTypedValue (0.00s)
=== RUN   TestShreddedVariantObjectWithListField
--- PASS: TestShreddedVariantObjectWithListField (0.00s)
=== RUN   TestShreddedVariantStringVsBinaryShredding
=== RUN   TestShreddedVariantStringVsBinaryShredding/string_into_STRING_typed_value
=== RUN   TestShreddedVariantStringVsBinaryShredding/bytes_into_STRING_typed_value_falls_back
=== RUN   TestShreddedVariantStringVsBinaryShredding/bytes_into_ByteArray_typed_value
=== RUN   TestShreddedVariantStringVsBinaryShredding/string_into_ByteArray_typed_value_falls_back
--- PASS: TestShreddedVariantStringVsBinaryShredding (0.00s)
    --- PASS: TestShreddedVariantStringVsBinaryShredding/string_into_STRING_typed_value (0.00s)
    --- PASS: TestShreddedVariantStringVsBinaryShredding/bytes_into_STRING_typed_value_falls_back (0.00s)
    --- PASS: TestShreddedVariantStringVsBinaryShredding/bytes_into_ByteArray_typed_value (0.00s)
    --- PASS: TestShreddedVariantStringVsBinaryShredding/string_into_ByteArray_typed_value_falls_back (0.00s)
=== RUN   TestShreddedVariantUUID
--- PASS: TestShreddedVariantUUID (0.00s)
=== RUN   TestShreddedVariantRawStructFallbackRead
--- PASS: TestShreddedVariantRawStructFallbackRead (0.00s)
=== RUN   TestVariantSetNonAssignableTarget
--- PASS: TestVariantSetNonAssignableTarget (0.00s)
=== RUN   TestVariantSchemaTag
--- PASS: TestVariantSchemaTag (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go	0.026s
/tests/outcome/outcome.py:483: FutureWarning: Possible nested set at position 2
  if re.search(r"^[[:space:]]*--- FAIL|^FAIL[[:space:]]", combined, re.MULTILINE):
/tests/outcome/outcome.py:483: FutureWarning: Possible nested set at position 28
  if re.search(r"^[[:space:]]*--- FAIL|^FAIL[[:space:]]", combined, re.MULTILINE):
=== RUN   TestFasthash
--- PASS: TestFasthash (0.00s)
=== RUN   TestBlock
--- PASS: TestBlock (0.00s)
=== RUN   TestSplitBlockFilter
=== RUN   TestSplitBlockFilter/filter
=== RUN   TestSplitBlockFilter/reader
=== RUN   TestSplitBlockFilter/Reset
--- PASS: TestSplitBlockFilter (0.00s)
    --- PASS: TestSplitBlockFilter/filter (0.00s)
    --- PASS: TestSplitBlockFilter/reader (0.00s)
    --- PASS: TestSplitBlockFilter/Reset (0.00s)
=== RUN   TestSplitBlockFilterBug1
--- PASS: TestSplitBlockFilterBug1 (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/bloom	0.003s
[outcome] ── PASS_TO_PASS (pristine tests) ──
[outcome] [apply] graded test patch applied via git-apply
=== RUN   TestCodecGrammarInvariantsRandomized
=== RUN   TestCodecGrammarInvariantsRandomized/seed_000
=== RUN   TestCodecGrammarInvariantsRandomized/seed_001
    codec_invariants_test.go:551: Decode of exact-size input: variant value: array element 0: variant value: decimal scale 161 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_002
=== RUN   TestCodecGrammarInvariantsRandomized/seed_003
=== RUN   TestCodecGrammarInvariantsRandomized/seed_004
=== RUN   TestCodecGrammarInvariantsRandomized/seed_005
=== RUN   TestCodecGrammarInvariantsRandomized/seed_006
=== RUN   TestCodecGrammarInvariantsRandomized/seed_007
=== RUN   TestCodecGrammarInvariantsRandomized/seed_008
=== RUN   TestCodecGrammarInvariantsRandomized/seed_009
=== RUN   TestCodecGrammarInvariantsRandomized/seed_010
=== RUN   TestCodecGrammarInvariantsRandomized/seed_011
=== RUN   TestCodecGrammarInvariantsRandomized/seed_012
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 233 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_013
=== RUN   TestCodecGrammarInvariantsRandomized/seed_014
=== RUN   TestCodecGrammarInvariantsRandomized/seed_015
=== RUN   TestCodecGrammarInvariantsRandomized/seed_016
=== RUN   TestCodecGrammarInvariantsRandomized/seed_017
=== RUN   TestCodecGrammarInvariantsRandomized/seed_018
=== RUN   TestCodecGrammarInvariantsRandomized/seed_019
=== RUN   TestCodecGrammarInvariantsRandomized/seed_020
=== RUN   TestCodecGrammarInvariantsRandomized/seed_021
=== RUN   TestCodecGrammarInvariantsRandomized/seed_022
=== RUN   TestCodecGrammarInvariantsRandomized/seed_023
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 57 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_024
=== RUN   TestCodecGrammarInvariantsRandomized/seed_025
=== RUN   TestCodecGrammarInvariantsRandomized/seed_026
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 85 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_027
=== RUN   TestCodecGrammarInvariantsRandomized/seed_028
=== RUN   TestCodecGrammarInvariantsRandomized/seed_029
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 193 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_030
=== RUN   TestCodecGrammarInvariantsRandomized/seed_031
=== RUN   TestCodecGrammarInvariantsRandomized/seed_032
=== RUN   TestCodecGrammarInvariantsRandomized/seed_033
=== RUN   TestCodecGrammarInvariantsRandomized/seed_034
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 61 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_035
    codec_invariants_test.go:551: Decode of exact-size input: variant value: object field "?<?)?": variant value: object field "": variant value: decimal scale 193 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_036
=== RUN   TestCodecGrammarInvariantsRandomized/seed_037
=== RUN   TestCodecGrammarInvariantsRandomized/seed_038
=== RUN   TestCodecGrammarInvariantsRandomized/seed_039
=== RUN   TestCodecGrammarInvariantsRandomized/seed_040
=== RUN   TestCodecGrammarInvariantsRandomized/seed_041
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 180 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_042
=== RUN   TestCodecGrammarInvariantsRandomized/seed_043
=== RUN   TestCodecGrammarInvariantsRandomized/seed_044
=== RUN   TestCodecGrammarInvariantsRandomized/seed_045
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 95 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_046
=== RUN   TestCodecGrammarInvariantsRandomized/seed_047
    codec_invariants_test.go:551: Decode of exact-size input: variant value: object field "": variant value: decimal scale 234 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_048
=== RUN   TestCodecGrammarInvariantsRandomized/seed_049
=== RUN   TestCodecGrammarInvariantsRandomized/seed_050
=== RUN   TestCodecGrammarInvariantsRandomized/seed_051
=== RUN   TestCodecGrammarInvariantsRandomized/seed_052
=== RUN   TestCodecGrammarInvariantsRandomized/seed_053
=== RUN   TestCodecGrammarInvariantsRandomized/seed_054
=== RUN   TestCodecGrammarInvariantsRandomized/seed_055
=== RUN   TestCodecGrammarInvariantsRandomized/seed_056
=== RUN   TestCodecGrammarInvariantsRandomized/seed_057
=== RUN   TestCodecGrammarInvariantsRandomized/seed_058
=== RUN   TestCodecGrammarInvariantsRandomized/seed_059
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 227 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_060
=== RUN   TestCodecGrammarInvariantsRandomized/seed_061
=== RUN   TestCodecGrammarInvariantsRandomized/seed_062
=== RUN   TestCodecGrammarInvariantsRandomized/seed_063
=== RUN   TestCodecGrammarInvariantsRandomized/seed_064
=== RUN   TestCodecGrammarInvariantsRandomized/seed_065
=== RUN   TestCodecGrammarInvariantsRandomized/seed_066
=== RUN   TestCodecGrammarInvariantsRandomized/seed_067
=== RUN   TestCodecGrammarInvariantsRandomized/seed_068
=== RUN   TestCodecGrammarInvariantsRandomized/seed_069
=== RUN   TestCodecGrammarInvariantsRandomized/seed_070
=== RUN   TestCodecGrammarInvariantsRandomized/seed_071
=== RUN   TestCodecGrammarInvariantsRandomized/seed_072
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 184 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_073
=== RUN   TestCodecGrammarInvariantsRandomized/seed_074
=== RUN   TestCodecGrammarInvariantsRandomized/seed_075
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 158 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_076
=== RUN   TestCodecGrammarInvariantsRandomized/seed_077
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 238 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_078
=== RUN   TestCodecGrammarInvariantsRandomized/seed_079
=== RUN   TestCodecGrammarInvariantsRandomized/seed_080
=== RUN   TestCodecGrammarInvariantsRandomized/seed_081
=== RUN   TestCodecGrammarInvariantsRandomized/seed_082
=== RUN   TestCodecGrammarInvariantsRandomized/seed_083
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 124 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_084
=== RUN   TestCodecGrammarInvariantsRandomized/seed_085
=== RUN   TestCodecGrammarInvariantsRandomized/seed_086
=== RUN   TestCodecGrammarInvariantsRandomized/seed_087
=== RUN   TestCodecGrammarInvariantsRandomized/seed_088
=== RUN   TestCodecGrammarInvariantsRandomized/seed_089
=== RUN   TestCodecGrammarInvariantsRandomized/seed_090
=== RUN   TestCodecGrammarInvariantsRandomized/seed_091
=== RUN   TestCodecGrammarInvariantsRandomized/seed_092
=== RUN   TestCodecGrammarInvariantsRandomized/seed_093
=== RUN   TestCodecGrammarInvariantsRandomized/seed_094
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 106 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_095
=== RUN   TestCodecGrammarInvariantsRandomized/seed_096
=== RUN   TestCodecGrammarInvariantsRandomized/seed_097
=== RUN   TestCodecGrammarInvariantsRandomized/seed_098
=== RUN   TestCodecGrammarInvariantsRandomized/seed_099
=== RUN   TestCodecGrammarInvariantsRandomized/seed_100
=== RUN   TestCodecGrammarInvariantsRandomized/seed_101
=== RUN   TestCodecGrammarInvariantsRandomized/seed_102
=== RUN   TestCodecGrammarInvariantsRandomized/seed_103
=== RUN   TestCodecGrammarInvariantsRandomized/seed_104
=== RUN   TestCodecGrammarInvariantsRandomized/seed_105
=== RUN   TestCodecGrammarInvariantsRandomized/seed_106
=== RUN   TestCodecGrammarInvariantsRandomized/seed_107
=== RUN   TestCodecGrammarInvariantsRandomized/seed_108
=== RUN   TestCodecGrammarInvariantsRandomized/seed_109
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 63 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_110
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 125 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_111
=== RUN   TestCodecGrammarInvariantsRandomized/seed_112
=== RUN   TestCodecGrammarInvariantsRandomized/seed_113
=== RUN   TestCodecGrammarInvariantsRandomized/seed_114
=== RUN   TestCodecGrammarInvariantsRandomized/seed_115
=== RUN   TestCodecGrammarInvariantsRandomized/seed_116
=== RUN   TestCodecGrammarInvariantsRandomized/seed_117
=== RUN   TestCodecGrammarInvariantsRandomized/seed_118
=== RUN   TestCodecGrammarInvariantsRandomized/seed_119
=== RUN   TestCodecGrammarInvariantsRandomized/seed_120
=== RUN   TestCodecGrammarInvariantsRandomized/seed_121
=== RUN   TestCodecGrammarInvariantsRandomized/seed_122
=== RUN   TestCodecGrammarInvariantsRandomized/seed_123
=== RUN   TestCodecGrammarInvariantsRandomized/seed_124
=== RUN   TestCodecGrammarInvariantsRandomized/seed_125
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 57 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_126
    codec_invariants_test.go:551: Decode of exact-size input: variant value: array element 0: variant value: decimal scale 128 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_127
=== RUN   TestCodecGrammarInvariantsRandomized/seed_128
=== RUN   TestCodecGrammarInvariantsRandomized/seed_129
=== RUN   TestCodecGrammarInvariantsRandomized/seed_130
=== RUN   TestCodecGrammarInvariantsRandomized/seed_131
=== RUN   TestCodecGrammarInvariantsRandomized/seed_132
=== RUN   TestCodecGrammarInvariantsRandomized/seed_133
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 41 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_134
=== RUN   TestCodecGrammarInvariantsRandomized/seed_135
=== RUN   TestCodecGrammarInvariantsRandomized/seed_136
=== RUN   TestCodecGrammarInvariantsRandomized/seed_137
=== RUN   TestCodecGrammarInvariantsRandomized/seed_138
=== RUN   TestCodecGrammarInvariantsRandomized/seed_139
    codec_invariants_test.go:551: Decode of exact-size input: variant value: object field "o\x15Dm": variant value: decimal scale 64 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_140
    codec_invariants_test.go:551: Decode of exact-size input: variant value: array element 0: variant value: decimal scale 129 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_141
=== RUN   TestCodecGrammarInvariantsRandomized/seed_142
=== RUN   TestCodecGrammarInvariantsRandomized/seed_143
=== RUN   TestCodecGrammarInvariantsRandomized/seed_144
=== RUN   TestCodecGrammarInvariantsRandomized/seed_145
=== RUN   TestCodecGrammarInvariantsRandomized/seed_146
=== RUN   TestCodecGrammarInvariantsRandomized/seed_147
=== RUN   TestCodecGrammarInvariantsRandomized/seed_148
=== RUN   TestCodecGrammarInvariantsRandomized/seed_149
=== RUN   TestCodecGrammarInvariantsRandomized/seed_150
=== RUN   TestCodecGrammarInvariantsRandomized/seed_151
    codec_invariants_test.go:551: Decode of exact-size input: variant value: array element 0: variant value: decimal scale 184 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_152
=== RUN   TestCodecGrammarInvariantsRandomized/seed_153
=== RUN   TestCodecGrammarInvariantsRandomized/seed_154
=== RUN   TestCodecGrammarInvariantsRandomized/seed_155
=== RUN   TestCodecGrammarInvariantsRandomized/seed_156
=== RUN   TestCodecGrammarInvariantsRandomized/seed_157
=== RUN   TestCodecGrammarInvariantsRandomized/seed_158
=== RUN   TestCodecGrammarInvariantsRandomized/seed_159
=== RUN   TestCodecGrammarInvariantsRandomized/seed_160
=== RUN   TestCodecGrammarInvariantsRandomized/seed_161
=== RUN   TestCodecGrammarInvariantsRandomized/seed_162
=== RUN   TestCodecGrammarInvariantsRandomized/seed_163
=== RUN   TestCodecGrammarInvariantsRandomized/seed_164
=== RUN   TestCodecGrammarInvariantsRandomized/seed_165
=== RUN   TestCodecGrammarInvariantsRandomized/seed_166
=== RUN   TestCodecGrammarInvariantsRandomized/seed_167
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 148 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_168
=== RUN   TestCodecGrammarInvariantsRandomized/seed_169
=== RUN   TestCodecGrammarInvariantsRandomized/seed_170
=== RUN   TestCodecGrammarInvariantsRandomized/seed_171
=== RUN   TestCodecGrammarInvariantsRandomized/seed_172
=== RUN   TestCodecGrammarInvariantsRandomized/seed_173
=== RUN   TestCodecGrammarInvariantsRandomized/seed_174
=== RUN   TestCodecGrammarInvariantsRandomized/seed_175
=== RUN   TestCodecGrammarInvariantsRandomized/seed_176
=== RUN   TestCodecGrammarInvariantsRandomized/seed_177
=== RUN   TestCodecGrammarInvariantsRandomized/seed_178
=== RUN   TestCodecGrammarInvariantsRandomized/seed_179
=== RUN   TestCodecGrammarInvariantsRandomized/seed_180
=== RUN   TestCodecGrammarInvariantsRandomized/seed_181
=== RUN   TestCodecGrammarInvariantsRandomized/seed_182
=== RUN   TestCodecGrammarInvariantsRandomized/seed_183
=== RUN   TestCodecGrammarInvariantsRandomized/seed_184
=== RUN   TestCodecGrammarInvariantsRandomized/seed_185
=== RUN   TestCodecGrammarInvariantsRandomized/seed_186
=== RUN   TestCodecGrammarInvariantsRandomized/seed_187
=== RUN   TestCodecGrammarInvariantsRandomized/seed_188
=== RUN   TestCodecGrammarInvariantsRandomized/seed_189
=== RUN   TestCodecGrammarInvariantsRandomized/seed_190
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 56 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_191
=== RUN   TestCodecGrammarInvariantsRandomized/seed_192
=== RUN   TestCodecGrammarInvariantsRandomized/seed_193
=== RUN   TestCodecGrammarInvariantsRandomized/seed_194
=== RUN   TestCodecGrammarInvariantsRandomized/seed_195
=== RUN   TestCodecGrammarInvariantsRandomized/seed_196
=== RUN   TestCodecGrammarInvariantsRandomized/seed_197
=== RUN   TestCodecGrammarInvariantsRandomized/seed_198
=== RUN   TestCodecGrammarInvariantsRandomized/seed_199
=== RUN   TestCodecGrammarInvariantsRandomized/seed_200
=== RUN   TestCodecGrammarInvariantsRandomized/seed_201
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 115 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_202
=== RUN   TestCodecGrammarInvariantsRandomized/seed_203
=== RUN   TestCodecGrammarInvariantsRandomized/seed_204
=== RUN   TestCodecGrammarInvariantsRandomized/seed_205
=== RUN   TestCodecGrammarInvariantsRandomized/seed_206
=== RUN   TestCodecGrammarInvariantsRandomized/seed_207
=== RUN   TestCodecGrammarInvariantsRandomized/seed_208
=== RUN   TestCodecGrammarInvariantsRandomized/seed_209
=== RUN   TestCodecGrammarInvariantsRandomized/seed_210
=== RUN   TestCodecGrammarInvariantsRandomized/seed_211
=== RUN   TestCodecGrammarInvariantsRandomized/seed_212
=== RUN   TestCodecGrammarInvariantsRandomized/seed_213
=== RUN   TestCodecGrammarInvariantsRandomized/seed_214
=== RUN   TestCodecGrammarInvariantsRandomized/seed_215
=== RUN   TestCodecGrammarInvariantsRandomized/seed_216
=== RUN   TestCodecGrammarInvariantsRandomized/seed_217
=== RUN   TestCodecGrammarInvariantsRandomized/seed_218
=== RUN   TestCodecGrammarInvariantsRandomized/seed_219
=== RUN   TestCodecGrammarInvariantsRandomized/seed_220
=== RUN   TestCodecGrammarInvariantsRandomized/seed_221
=== RUN   TestCodecGrammarInvariantsRandomized/seed_222
=== RUN   TestCodecGrammarInvariantsRandomized/seed_223
=== RUN   TestCodecGrammarInvariantsRandomized/seed_224
=== RUN   TestCodecGrammarInvariantsRandomized/seed_225
=== RUN   TestCodecGrammarInvariantsRandomized/seed_226
=== RUN   TestCodecGrammarInvariantsRandomized/seed_227
=== RUN   TestCodecGrammarInvariantsRandomized/seed_228
=== RUN   TestCodecGrammarInvariantsRandomized/seed_229
=== RUN   TestCodecGrammarInvariantsRandomized/seed_230
=== RUN   TestCodecGrammarInvariantsRandomized/seed_231
=== RUN   TestCodecGrammarInvariantsRandomized/seed_232
=== RUN   TestCodecGrammarInvariantsRandomized/seed_233
=== RUN   TestCodecGrammarInvariantsRandomized/seed_234
    codec_invariants_test.go:551: Decode of exact-size input: variant value: array element 0: variant value: decimal scale 97 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_235
=== RUN   TestCodecGrammarInvariantsRandomized/seed_236
=== RUN   TestCodecGrammarInvariantsRandomized/seed_237
=== RUN   TestCodecGrammarInvariantsRandomized/seed_238
=== RUN   TestCodecGrammarInvariantsRandomized/seed_239
=== RUN   TestCodecGrammarInvariantsRandomized/seed_240
=== RUN   TestCodecGrammarInvariantsRandomized/seed_241
=== RUN   TestCodecGrammarInvariantsRandomized/seed_242
=== RUN   TestCodecGrammarInvariantsRandomized/seed_243
=== RUN   TestCodecGrammarInvariantsRandomized/seed_244
=== RUN   TestCodecGrammarInvariantsRandomized/seed_245
=== RUN   TestCodecGrammarInvariantsRandomized/seed_246
=== RUN   TestCodecGrammarInvariantsRandomized/seed_247
=== RUN   TestCodecGrammarInvariantsRandomized/seed_248
=== RUN   TestCodecGrammarInvariantsRandomized/seed_249
=== RUN   TestCodecGrammarInvariantsRandomized/seed_250
=== RUN   TestCodecGrammarInvariantsRandomized/seed_251
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 93 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_252
=== RUN   TestCodecGrammarInvariantsRandomized/seed_253
=== RUN   TestCodecGrammarInvariantsRandomized/seed_254
=== RUN   TestCodecGrammarInvariantsRandomized/seed_255
=== RUN   TestCodecGrammarInvariantsRandomized/seed_256
=== RUN   TestCodecGrammarInvariantsRandomized/seed_257
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 167 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_258
=== RUN   TestCodecGrammarInvariantsRandomized/seed_259
=== RUN   TestCodecGrammarInvariantsRandomized/seed_260
=== RUN   TestCodecGrammarInvariantsRandomized/seed_261
=== RUN   TestCodecGrammarInvariantsRandomized/seed_262
=== RUN   TestCodecGrammarInvariantsRandomized/seed_263
=== RUN   TestCodecGrammarInvariantsRandomized/seed_264
=== RUN   TestCodecGrammarInvariantsRandomized/seed_265
=== RUN   TestCodecGrammarInvariantsRandomized/seed_266
=== RUN   TestCodecGrammarInvariantsRandomized/seed_267
=== RUN   TestCodecGrammarInvariantsRandomized/seed_268
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 159 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_269
=== RUN   TestCodecGrammarInvariantsRandomized/seed_270
=== RUN   TestCodecGrammarInvariantsRandomized/seed_271
=== RUN   TestCodecGrammarInvariantsRandomized/seed_272
=== RUN   TestCodecGrammarInvariantsRandomized/seed_273
=== RUN   TestCodecGrammarInvariantsRandomized/seed_274
=== RUN   TestCodecGrammarInvariantsRandomized/seed_275
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 51 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_276
=== RUN   TestCodecGrammarInvariantsRandomized/seed_277
=== RUN   TestCodecGrammarInvariantsRandomized/seed_278
=== RUN   TestCodecGrammarInvariantsRandomized/seed_279
=== RUN   TestCodecGrammarInvariantsRandomized/seed_280
=== RUN   TestCodecGrammarInvariantsRandomized/seed_281
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 112 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_282
=== RUN   TestCodecGrammarInvariantsRandomized/seed_283
=== RUN   TestCodecGrammarInvariantsRandomized/seed_284
=== RUN   TestCodecGrammarInvariantsRandomized/seed_285
=== RUN   TestCodecGrammarInvariantsRandomized/seed_286
=== RUN   TestCodecGrammarInvariantsRandomized/seed_287
=== RUN   TestCodecGrammarInvariantsRandomized/seed_288
=== RUN   TestCodecGrammarInvariantsRandomized/seed_289
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 239 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_290
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 245 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_291
=== RUN   TestCodecGrammarInvariantsRandomized/seed_292
=== RUN   TestCodecGrammarInvariantsRandomized/seed_293
=== RUN   TestCodecGrammarInvariantsRandomized/seed_294
=== RUN   TestCodecGrammarInvariantsRandomized/seed_295
=== RUN   TestCodecGrammarInvariantsRandomized/seed_296
=== RUN   TestCodecGrammarInvariantsRandomized/seed_297
=== RUN   TestCodecGrammarInvariantsRandomized/seed_298
=== RUN   TestCodecGrammarInvariantsRandomized/seed_299
--- FAIL: TestCodecGrammarInvariantsRandomized (0.01s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_000 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_001 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_002 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_003 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_004 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_005 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_006 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_007 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_008 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_009 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_010 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_011 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_012 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_013 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_014 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_015 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_016 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_017 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_018 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_019 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_020 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_021 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_022 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_023 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_024 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_025 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_026 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_027 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_028 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_029 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_030 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_031 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_032 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_033 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_034 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_035 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_036 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_037 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_038 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_039 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_040 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_041 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_042 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_043 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_044 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_045 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_046 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_047 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_048 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_049 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_050 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_051 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_052 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_053 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_054 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_055 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_056 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_057 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_058 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_059 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_060 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_061 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_062 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_063 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_064 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_065 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_066 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_067 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_068 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_069 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_070 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_071 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_072 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_073 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_074 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_075 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_076 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_077 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_078 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_079 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_080 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_081 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_082 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_083 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_084 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_085 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_086 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_087 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_088 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_089 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_090 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_091 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_092 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_093 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_094 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_095 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_096 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_097 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_098 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_099 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_100 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_101 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_102 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_103 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_104 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_105 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_106 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_107 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_108 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_109 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_110 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_111 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_112 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_113 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_114 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_115 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_116 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_117 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_118 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_119 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_120 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_121 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_122 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_123 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_124 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_125 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_126 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_127 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_128 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_129 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_130 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_131 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_132 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_133 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_134 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_135 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_136 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_137 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_138 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_139 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_140 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_141 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_142 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_143 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_144 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_145 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_146 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_147 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_148 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_149 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_150 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_151 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_152 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_153 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_154 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_155 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_156 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_157 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_158 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_159 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_160 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_161 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_162 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_163 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_164 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_165 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_166 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_167 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_168 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_169 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_170 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_171 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_172 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_173 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_174 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_175 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_176 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_177 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_178 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_179 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_180 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_181 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_182 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_183 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_184 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_185 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_186 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_187 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_188 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_189 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_190 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_191 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_192 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_193 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_194 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_195 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_196 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_197 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_198 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_199 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_200 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_201 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_202 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_203 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_204 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_205 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_206 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_207 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_208 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_209 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_210 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_211 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_212 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_213 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_214 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_215 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_216 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_217 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_218 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_219 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_220 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_221 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_222 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_223 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_224 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_225 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_226 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_227 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_228 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_229 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_230 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_231 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_232 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_233 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_234 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_235 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_236 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_237 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_238 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_239 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_240 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_241 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_242 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_243 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_244 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_245 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_246 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_247 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_248 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_249 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_250 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_251 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_252 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_253 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_254 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_255 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_256 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_257 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_258 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_259 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_260 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_261 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_262 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_263 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_264 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_265 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_266 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_267 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_268 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_269 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_270 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_271 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_272 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_273 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_274 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_275 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_276 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_277 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_278 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_279 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_280 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_281 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_282 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_283 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_284 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_285 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_286 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_287 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_288 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_289 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_290 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_291 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_292 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_293 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_294 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_295 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_296 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_297 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_298 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_299 (0.00s)
=== RUN   TestDecodeMetadataRejectsCorruptSizes
    decoding_test.go:100: DecodeMetadata error = "variant metadata: dictionary of 200 strings exceeds data of length 2", want dictionary size error
--- FAIL: TestDecodeMetadataRejectsCorruptSizes (0.00s)
=== RUN   FuzzDecodeMetadata
=== RUN   FuzzDecodeMetadata/seed#0
=== RUN   FuzzDecodeMetadata/seed#1
=== RUN   FuzzDecodeMetadata/seed#2
=== RUN   FuzzDecodeMetadata/seed#3
=== RUN   FuzzDecodeMetadata/seed#4
=== RUN   FuzzDecodeMetadata/seed#5
=== RUN   FuzzDecodeMetadata/seed#6
=== RUN   FuzzDecodeMetadata/seed#7
=== RUN   FuzzDecodeMetadata/seed#8
=== RUN   FuzzDecodeMetadata/seed#9
=== RUN   FuzzDecodeMetadata/seed#10
=== RUN   FuzzDecodeMetadata/seed#11
=== RUN   FuzzDecodeMetadata/seed#12
=== RUN   FuzzDecodeMetadata/seed#13
=== RUN   FuzzDecodeMetadata/seed#14
=== RUN   FuzzDecodeMetadata/seed#15
=== RUN   FuzzDecodeMetadata/seed#16
=== RUN   FuzzDecodeMetadata/seed#17
=== RUN   FuzzDecodeMetadata/seed#18
=== RUN   FuzzDecodeMetadata/seed#19
=== RUN   FuzzDecodeMetadata/seed#20
=== RUN   FuzzDecodeMetadata/seed#21
=== RUN   FuzzDecodeMetadata/seed#22
=== RUN   FuzzDecodeMetadata/seed#23
=== RUN   FuzzDecodeMetadata/seed#24
=== RUN   FuzzDecodeMetadata/seed#25
=== RUN   FuzzDecodeMetadata/seed#26
=== RUN   FuzzDecodeMetadata/seed#27
=== RUN   FuzzDecodeMetadata/seed#28
=== RUN   FuzzDecodeMetadata/seed#29
=== RUN   FuzzDecodeMetadata/seed#30
=== RUN   FuzzDecodeMetadata/86be6fd649314378
--- PASS: FuzzDecodeMetadata (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#0 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#1 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#2 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#3 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#4 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#5 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#6 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#7 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#8 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#9 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#10 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#11 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#12 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#13 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#14 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#15 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#16 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#17 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#18 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#19 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#20 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#21 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#22 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#23 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#24 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#25 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#26 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#27 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#28 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#29 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#30 (0.00s)
    --- PASS: FuzzDecodeMetadata/86be6fd649314378 (0.00s)
=== RUN   FuzzDecode
=== RUN   FuzzDecode/seed#0
=== RUN   FuzzDecode/seed#1
=== RUN   FuzzDecode/seed#2
=== RUN   FuzzDecode/seed#3
=== RUN   FuzzDecode/seed#4
=== RUN   FuzzDecode/seed#5
=== RUN   FuzzDecode/seed#6
=== RUN   FuzzDecode/seed#7
=== RUN   FuzzDecode/seed#8
=== RUN   FuzzDecode/seed#9
=== RUN   FuzzDecode/seed#10
=== RUN   FuzzDecode/seed#11
=== RUN   FuzzDecode/seed#12
=== RUN   FuzzDecode/seed#13
=== RUN   FuzzDecode/seed#14
=== RUN   FuzzDecode/seed#15
=== RUN   FuzzDecode/seed#16
=== RUN   FuzzDecode/seed#17
=== RUN   FuzzDecode/seed#18
=== RUN   FuzzDecode/seed#19
=== RUN   FuzzDecode/seed#20
=== RUN   FuzzDecode/seed#21
=== RUN   FuzzDecode/seed#22
=== RUN   FuzzDecode/seed#23
=== RUN   FuzzDecode/seed#24
=== RUN   FuzzDecode/seed#25
=== RUN   FuzzDecode/seed#26
=== RUN   FuzzDecode/seed#27
=== RUN   FuzzDecode/seed#28
=== RUN   FuzzDecode/seed#29
=== RUN   FuzzDecode/seed#30
=== RUN   FuzzDecode/cb747093f75460a9
--- PASS: FuzzDecode (0.00s)
    --- PASS: FuzzDecode/seed#0 (0.00s)
    --- PASS: FuzzDecode/seed#1 (0.00s)
    --- PASS: FuzzDecode/seed#2 (0.00s)
    --- PASS: FuzzDecode/seed#3 (0.00s)
    --- PASS: FuzzDecode/seed#4 (0.00s)
    --- PASS: FuzzDecode/seed#5 (0.00s)
    --- PASS: FuzzDecode/seed#6 (0.00s)
    --- PASS: FuzzDecode/seed#7 (0.00s)
    --- PASS: FuzzDecode/seed#8 (0.00s)
    --- PASS: FuzzDecode/seed#9 (0.00s)
    --- PASS: FuzzDecode/seed#10 (0.00s)
    --- PASS: FuzzDecode/seed#11 (0.00s)
    --- PASS: FuzzDecode/seed#12 (0.00s)
    --- PASS: FuzzDecode/seed#13 (0.00s)
    --- PASS: FuzzDecode/seed#14 (0.00s)
    --- PASS: FuzzDecode/seed#15 (0.00s)
    --- PASS: FuzzDecode/seed#16 (0.00s)
    --- PASS: FuzzDecode/seed#17 (0.00s)
    --- PASS: FuzzDecode/seed#18 (0.00s)
    --- PASS: FuzzDecode/seed#19 (0.00s)
    --- PASS: FuzzDecode/seed#20 (0.00s)
    --- PASS: FuzzDecode/seed#21 (0.00s)
    --- PASS: FuzzDecode/seed#22 (0.00s)
    --- PASS: FuzzDecode/seed#23 (0.00s)
    --- PASS: FuzzDecode/seed#24 (0.00s)
    --- PASS: FuzzDecode/seed#25 (0.00s)
    --- PASS: FuzzDecode/seed#26 (0.00s)
    --- PASS: FuzzDecode/seed#27 (0.00s)
    --- PASS: FuzzDecode/seed#28 (0.00s)
    --- PASS: FuzzDecode/seed#29 (0.00s)
    --- PASS: FuzzDecode/seed#30 (0.00s)
    --- PASS: FuzzDecode/cb747093f75460a9 (0.00s)
FAIL
FAIL	github.com/parquet-go/parquet-go/variant	0.017s
FAIL
=== RUN   TestCodecGrammarInvariants
=== RUN   TestCodecGrammarInvariants/object_region_65535
--- PASS: TestCodecGrammarInvariants (0.00s)
    --- PASS: TestCodecGrammarInvariants/object_region_65535 (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.003s
=== RUN   TestCodecGrammarInvariants
=== RUN   TestCodecGrammarInvariants/object_unsorted_input
--- PASS: TestCodecGrammarInvariants (0.00s)
    --- PASS: TestCodecGrammarInvariants/object_unsorted_input (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.005s
=== RUN   TestCodecGrammarInvariants
=== RUN   TestCodecGrammarInvariants/object_255
--- PASS: TestCodecGrammarInvariants (0.00s)
    --- PASS: TestCodecGrammarInvariants/object_255 (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.007s
=== RUN   TestCodecGrammarInvariants
=== RUN   TestCodecGrammarInvariants/object_256
--- PASS: TestCodecGrammarInvariants (0.00s)
    --- PASS: TestCodecGrammarInvariants/object_256 (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.006s
=== RUN   TestCodecGrammarInvariants
=== RUN   TestCodecGrammarInvariants/object_region_256
--- PASS: TestCodecGrammarInvariants (0.00s)
    --- PASS: TestCodecGrammarInvariants/object_region_256 (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.003s
=== RUN   TestCodecGrammarInvariants
=== RUN   TestCodecGrammarInvariants/metadata_region_65535
--- PASS: TestCodecGrammarInvariants (0.00s)
    --- PASS: TestCodecGrammarInvariants/metadata_region_65535 (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.003s
=== RUN   TestCodecGrammarInvariants
=== RUN   TestCodecGrammarInvariants/object_region_65536
--- PASS: TestCodecGrammarInvariants (0.00s)
    --- PASS: TestCodecGrammarInvariants/object_region_65536 (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.004s
=== RUN   TestCodecGrammarInvariants
=== RUN   TestCodecGrammarInvariants/metadata_region_65536
--- PASS: TestCodecGrammarInvariants (0.00s)
    --- PASS: TestCodecGrammarInvariants/metadata_region_65536 (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.006s
=== RUN   TestCodecGrammarInvariants
=== RUN   TestCodecGrammarInvariants/nested
--- PASS: TestCodecGrammarInvariants (0.00s)
    --- PASS: TestCodecGrammarInvariants/nested (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.005s
=== RUN   TestCodecGrammarInvariants
=== RUN   TestCodecGrammarInvariants/object_field_ids_2byte
--- PASS: TestCodecGrammarInvariants (0.01s)
    --- PASS: TestCodecGrammarInvariants/object_field_ids_2byte (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.010s
=== RUN   TestCodecGrammarInvariants
=== RUN   TestCodecGrammarInvariants/metadata_region_256
--- PASS: TestCodecGrammarInvariants (0.00s)
    --- PASS: TestCodecGrammarInvariants/metadata_region_256 (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.004s
=== RUN   TestCodecGrammarInvariants
=== RUN   TestCodecGrammarInvariants/null
--- PASS: TestCodecGrammarInvariants (0.00s)
    --- PASS: TestCodecGrammarInvariants/null (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.005s
=== RUN   TestCodecGrammarInvariants
=== RUN   TestCodecGrammarInvariants/timestamp_nanos
--- PASS: TestCodecGrammarInvariants (0.00s)
    --- PASS: TestCodecGrammarInvariants/timestamp_nanos (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.004s
=== RUN   TestCodecGrammarInvariants
=== RUN   TestCodecGrammarInvariants/timestamp_ntz_ns
--- PASS: TestCodecGrammarInvariants (0.00s)
    --- PASS: TestCodecGrammarInvariants/timestamp_ntz_ns (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.004s
=== RUN   TestCodecGrammarInvariants
=== RUN   TestCodecGrammarInvariants/binary_empty
--- PASS: TestCodecGrammarInvariants (0.00s)
    --- PASS: TestCodecGrammarInvariants/binary_empty (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.003s
=== RUN   TestDecodeRejectsCorruptSizes
=== RUN   TestDecodeRejectsCorruptSizes/object_element_count_exceeds_input
    decoding_test.go:62: Decode error = "variant value: object of 2147483647 elements exceeds data of length 4", want error containing "element count"
--- FAIL: TestDecodeRejectsCorruptSizes (0.00s)
    --- FAIL: TestDecodeRejectsCorruptSizes/object_element_count_exceeds_input (0.00s)
FAIL
FAIL	github.com/parquet-go/parquet-go/variant	0.003s
FAIL
=== RUN   TestDecodeRejectsCorruptSizes
=== RUN   TestDecodeRejectsCorruptSizes/array_element_count_exceeds_input
    decoding_test.go:62: Decode error = "variant value: array of 2147483647 elements exceeds data of length 4", want error containing "element count"
--- FAIL: TestDecodeRejectsCorruptSizes (0.00s)
    --- FAIL: TestDecodeRejectsCorruptSizes/array_element_count_exceeds_input (0.00s)
FAIL
FAIL	github.com/parquet-go/parquet-go/variant	0.004s
FAIL
=== RUN   TestDecodeRejectsCorruptSizes
=== RUN   TestDecodeRejectsCorruptSizes/duplicate_object_field_names
    decoding_test.go:62: Decode error = "variant value: object has duplicate field \"a\"", want error containing "duplicate object field"
--- FAIL: TestDecodeRejectsCorruptSizes (0.00s)
    --- FAIL: TestDecodeRejectsCorruptSizes/duplicate_object_field_names (0.00s)
FAIL
FAIL	github.com/parquet-go/parquet-go/variant	0.004s
FAIL
=== RUN   TestDecodeRejectsCorruptSizes
=== RUN   TestDecodeRejectsCorruptSizes/duplicate_object_field_names_out_of_order
    decoding_test.go:62: Decode error = "variant value: object field \"a\" is listed after \"b\", fields must be in lexicographic order", want error containing "duplicate object field"
--- FAIL: TestDecodeRejectsCorruptSizes (0.00s)
    --- FAIL: TestDecodeRejectsCorruptSizes/duplicate_object_field_names_out_of_order (0.00s)
FAIL
FAIL	github.com/parquet-go/parquet-go/variant	0.005s
FAIL
=== RUN   TestDecodeRejectsInvalidUTF8
=== RUN   TestDecodeRejectsInvalidUTF8/short_string
--- PASS: TestDecodeRejectsInvalidUTF8 (0.00s)
    --- PASS: TestDecodeRejectsInvalidUTF8/short_string (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.002s
=== RUN   TestDecodeRejectsInvalidUTF8
=== RUN   TestDecodeRejectsInvalidUTF8/string_primitive
--- PASS: TestDecodeRejectsInvalidUTF8 (0.00s)
    --- PASS: TestDecodeRejectsInvalidUTF8/string_primitive (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.005s
=== RUN   TestDecodeRejectsInvalidUTF8
=== RUN   TestDecodeRejectsInvalidUTF8/metadata_dictionary_entry
--- PASS: TestDecodeRejectsInvalidUTF8 (0.00s)
    --- PASS: TestDecodeRejectsInvalidUTF8/metadata_dictionary_entry (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.004s
=== RUN   TestMarshalTimeTime
=== RUN   TestMarshalTimeTime/microsecond_precision
--- PASS: TestMarshalTimeTime (0.00s)
    --- PASS: TestMarshalTimeTime/microsecond_precision (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.003s
=== RUN   TestMarshalTimeTime
=== RUN   TestMarshalTimeTime/nanosecond_precision
--- PASS: TestMarshalTimeTime (0.00s)
    --- PASS: TestMarshalTimeTime/nanosecond_precision (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.002s
=== RUN   TestMarshalTimeTime
=== RUN   TestMarshalTimeTime/non-UTC_zone_keeps_the_instant
--- PASS: TestMarshalTimeTime (0.00s)
    --- PASS: TestMarshalTimeTime/non-UTC_zone_keeps_the_instant (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.003s
=== RUN   TestSpecConformanceDecode
=== RUN   TestSpecConformanceDecode/object_primitive
--- PASS: TestSpecConformanceDecode (0.00s)
    --- PASS: TestSpecConformanceDecode/object_primitive (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.003s
=== RUN   TestSpecConformanceDecode
=== RUN   TestSpecConformanceDecode/array_nested
--- PASS: TestSpecConformanceDecode (0.00s)
    --- PASS: TestSpecConformanceDecode/array_nested (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.003s
=== RUN   TestSpecConformanceDecode
=== RUN   TestSpecConformanceDecode/primitive_timestamp_nanos
--- PASS: TestSpecConformanceDecode (0.00s)
    --- PASS: TestSpecConformanceDecode/primitive_timestamp_nanos (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.003s
=== RUN   TestSpecConformanceDecode
=== RUN   TestSpecConformanceDecode/primitive_timestampntz_nanos
--- PASS: TestSpecConformanceDecode (0.00s)
    --- PASS: TestSpecConformanceDecode/primitive_timestampntz_nanos (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.003s
=== RUN   TestSpecConformanceDecode
=== RUN   TestSpecConformanceDecode/object_nested
--- PASS: TestSpecConformanceDecode (0.00s)
    --- PASS: TestSpecConformanceDecode/object_nested (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.003s
=== RUN   TestSpecConformanceRoundTrip
=== RUN   TestSpecConformanceRoundTrip/object_primitive
--- PASS: TestSpecConformanceRoundTrip (0.00s)
    --- PASS: TestSpecConformanceRoundTrip/object_primitive (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.003s
=== RUN   TestSpecConformanceRoundTrip
=== RUN   TestSpecConformanceRoundTrip/primitive_timestamp_nanos
--- PASS: TestSpecConformanceRoundTrip (0.00s)
    --- PASS: TestSpecConformanceRoundTrip/primitive_timestamp_nanos (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.003s
=== RUN   TestSpecConformanceRoundTrip
=== RUN   TestSpecConformanceRoundTrip/array_nested
--- PASS: TestSpecConformanceRoundTrip (0.00s)
    --- PASS: TestSpecConformanceRoundTrip/array_nested (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.020s
=== RUN   TestSpecConformanceRoundTrip
=== RUN   TestSpecConformanceRoundTrip/primitive_timestampntz_nanos
--- PASS: TestSpecConformanceRoundTrip (0.00s)
    --- PASS: TestSpecConformanceRoundTrip/primitive_timestampntz_nanos (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.006s
=== RUN   TestSpecConformanceRoundTrip
=== RUN   TestSpecConformanceRoundTrip/object_nested
--- PASS: TestSpecConformanceRoundTrip (0.00s)
    --- PASS: TestSpecConformanceRoundTrip/object_nested (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.004s
=== RUN   TestSpecConformanceRoundTrip
=== RUN   TestSpecConformanceRoundTrip/short_string
--- PASS: TestSpecConformanceRoundTrip (0.00s)
    --- PASS: TestSpecConformanceRoundTrip/short_string (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.003s
[outcome] [attribute] group is RED -- re-running 40 ids individually to attribute
=== RUN   FuzzDecode
=== RUN   FuzzDecode/seed#0
=== RUN   FuzzDecode/seed#1
=== RUN   FuzzDecode/seed#2
=== RUN   FuzzDecode/seed#3
=== RUN   FuzzDecode/seed#4
=== RUN   FuzzDecode/seed#5
=== RUN   FuzzDecode/seed#6
=== RUN   FuzzDecode/seed#7
=== RUN   FuzzDecode/seed#8
=== RUN   FuzzDecode/seed#9
=== RUN   FuzzDecode/seed#10
=== RUN   FuzzDecode/seed#11
=== RUN   FuzzDecode/seed#12
=== RUN   FuzzDecode/seed#13
=== RUN   FuzzDecode/seed#14
=== RUN   FuzzDecode/seed#15
=== RUN   FuzzDecode/seed#16
=== RUN   FuzzDecode/seed#17
=== RUN   FuzzDecode/seed#18
=== RUN   FuzzDecode/seed#19
=== RUN   FuzzDecode/seed#20
=== RUN   FuzzDecode/seed#21
=== RUN   FuzzDecode/seed#22
=== RUN   FuzzDecode/seed#23
=== RUN   FuzzDecode/seed#24
=== RUN   FuzzDecode/seed#25
=== RUN   FuzzDecode/seed#26
=== RUN   FuzzDecode/seed#27
=== RUN   FuzzDecode/seed#28
=== RUN   FuzzDecode/seed#29
=== RUN   FuzzDecode/seed#30
=== RUN   FuzzDecode/cb747093f75460a9
--- PASS: FuzzDecode (0.00s)
    --- PASS: FuzzDecode/seed#0 (0.00s)
    --- PASS: FuzzDecode/seed#1 (0.00s)
    --- PASS: FuzzDecode/seed#2 (0.00s)
    --- PASS: FuzzDecode/seed#3 (0.00s)
    --- PASS: FuzzDecode/seed#4 (0.00s)
    --- PASS: FuzzDecode/seed#5 (0.00s)
    --- PASS: FuzzDecode/seed#6 (0.00s)
    --- PASS: FuzzDecode/seed#7 (0.00s)
    --- PASS: FuzzDecode/seed#8 (0.00s)
    --- PASS: FuzzDecode/seed#9 (0.00s)
    --- PASS: FuzzDecode/seed#10 (0.00s)
    --- PASS: FuzzDecode/seed#11 (0.00s)
    --- PASS: FuzzDecode/seed#12 (0.00s)
    --- PASS: FuzzDecode/seed#13 (0.00s)
    --- PASS: FuzzDecode/seed#14 (0.00s)
    --- PASS: FuzzDecode/seed#15 (0.00s)
    --- PASS: FuzzDecode/seed#16 (0.00s)
    --- PASS: FuzzDecode/seed#17 (0.00s)
    --- PASS: FuzzDecode/seed#18 (0.00s)
    --- PASS: FuzzDecode/seed#19 (0.00s)
    --- PASS: FuzzDecode/seed#20 (0.00s)
    --- PASS: FuzzDecode/seed#21 (0.00s)
    --- PASS: FuzzDecode/seed#22 (0.00s)
    --- PASS: FuzzDecode/seed#23 (0.00s)
    --- PASS: FuzzDecode/seed#24 (0.00s)
    --- PASS: FuzzDecode/seed#25 (0.00s)
    --- PASS: FuzzDecode/seed#26 (0.00s)
    --- PASS: FuzzDecode/seed#27 (0.00s)
    --- PASS: FuzzDecode/seed#28 (0.00s)
    --- PASS: FuzzDecode/seed#29 (0.00s)
    --- PASS: FuzzDecode/seed#30 (0.00s)
    --- PASS: FuzzDecode/cb747093f75460a9 (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.005s
=== RUN   FuzzDecodeMetadata
=== RUN   FuzzDecodeMetadata/seed#0
=== RUN   FuzzDecodeMetadata/seed#1
=== RUN   FuzzDecodeMetadata/seed#2
=== RUN   FuzzDecodeMetadata/seed#3
=== RUN   FuzzDecodeMetadata/seed#4
=== RUN   FuzzDecodeMetadata/seed#5
=== RUN   FuzzDecodeMetadata/seed#6
=== RUN   FuzzDecodeMetadata/seed#7
=== RUN   FuzzDecodeMetadata/seed#8
=== RUN   FuzzDecodeMetadata/seed#9
=== RUN   FuzzDecodeMetadata/seed#10
=== RUN   FuzzDecodeMetadata/seed#11
=== RUN   FuzzDecodeMetadata/seed#12
=== RUN   FuzzDecodeMetadata/seed#13
=== RUN   FuzzDecodeMetadata/seed#14
=== RUN   FuzzDecodeMetadata/seed#15
=== RUN   FuzzDecodeMetadata/seed#16
=== RUN   FuzzDecodeMetadata/seed#17
=== RUN   FuzzDecodeMetadata/seed#18
=== RUN   FuzzDecodeMetadata/seed#19
=== RUN   FuzzDecodeMetadata/seed#20
=== RUN   FuzzDecodeMetadata/seed#21
=== RUN   FuzzDecodeMetadata/seed#22
=== RUN   FuzzDecodeMetadata/seed#23
=== RUN   FuzzDecodeMetadata/seed#24
=== RUN   FuzzDecodeMetadata/seed#25
=== RUN   FuzzDecodeMetadata/seed#26
=== RUN   FuzzDecodeMetadata/seed#27
=== RUN   FuzzDecodeMetadata/seed#28
=== RUN   FuzzDecodeMetadata/seed#29
=== RUN   FuzzDecodeMetadata/seed#30
=== RUN   FuzzDecodeMetadata/86be6fd649314378
--- PASS: FuzzDecodeMetadata (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#0 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#1 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#2 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#3 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#4 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#5 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#6 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#7 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#8 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#9 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#10 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#11 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#12 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#13 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#14 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#15 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#16 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#17 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#18 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#19 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#20 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#21 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#22 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#23 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#24 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#25 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#26 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#27 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#28 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#29 (0.00s)
    --- PASS: FuzzDecodeMetadata/seed#30 (0.00s)
    --- PASS: FuzzDecodeMetadata/86be6fd649314378 (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	0.004s
=== RUN   TestCodecGrammarInvariantsRandomized
=== RUN   TestCodecGrammarInvariantsRandomized/seed_000
=== RUN   TestCodecGrammarInvariantsRandomized/seed_001
    codec_invariants_test.go:551: Decode of exact-size input: variant value: array element 0: variant value: decimal scale 161 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_002
=== RUN   TestCodecGrammarInvariantsRandomized/seed_003
=== RUN   TestCodecGrammarInvariantsRandomized/seed_004
=== RUN   TestCodecGrammarInvariantsRandomized/seed_005
=== RUN   TestCodecGrammarInvariantsRandomized/seed_006
=== RUN   TestCodecGrammarInvariantsRandomized/seed_007
=== RUN   TestCodecGrammarInvariantsRandomized/seed_008
=== RUN   TestCodecGrammarInvariantsRandomized/seed_009
=== RUN   TestCodecGrammarInvariantsRandomized/seed_010
=== RUN   TestCodecGrammarInvariantsRandomized/seed_011
=== RUN   TestCodecGrammarInvariantsRandomized/seed_012
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 233 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_013
=== RUN   TestCodecGrammarInvariantsRandomized/seed_014
=== RUN   TestCodecGrammarInvariantsRandomized/seed_015
=== RUN   TestCodecGrammarInvariantsRandomized/seed_016
=== RUN   TestCodecGrammarInvariantsRandomized/seed_017
=== RUN   TestCodecGrammarInvariantsRandomized/seed_018
=== RUN   TestCodecGrammarInvariantsRandomized/seed_019
=== RUN   TestCodecGrammarInvariantsRandomized/seed_020
=== RUN   TestCodecGrammarInvariantsRandomized/seed_021
=== RUN   TestCodecGrammarInvariantsRandomized/seed_022
=== RUN   TestCodecGrammarInvariantsRandomized/seed_023
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 57 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_024
=== RUN   TestCodecGrammarInvariantsRandomized/seed_025
=== RUN   TestCodecGrammarInvariantsRandomized/seed_026
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 85 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_027
=== RUN   TestCodecGrammarInvariantsRandomized/seed_028
=== RUN   TestCodecGrammarInvariantsRandomized/seed_029
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 193 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_030
=== RUN   TestCodecGrammarInvariantsRandomized/seed_031
=== RUN   TestCodecGrammarInvariantsRandomized/seed_032
=== RUN   TestCodecGrammarInvariantsRandomized/seed_033
=== RUN   TestCodecGrammarInvariantsRandomized/seed_034
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 61 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_035
    codec_invariants_test.go:551: Decode of exact-size input: variant value: object field "?<?)?": variant value: object field "": variant value: decimal scale 193 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_036
=== RUN   TestCodecGrammarInvariantsRandomized/seed_037
=== RUN   TestCodecGrammarInvariantsRandomized/seed_038
=== RUN   TestCodecGrammarInvariantsRandomized/seed_039
=== RUN   TestCodecGrammarInvariantsRandomized/seed_040
=== RUN   TestCodecGrammarInvariantsRandomized/seed_041
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 180 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_042
=== RUN   TestCodecGrammarInvariantsRandomized/seed_043
=== RUN   TestCodecGrammarInvariantsRandomized/seed_044
=== RUN   TestCodecGrammarInvariantsRandomized/seed_045
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 95 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_046
=== RUN   TestCodecGrammarInvariantsRandomized/seed_047
    codec_invariants_test.go:551: Decode of exact-size input: variant value: object field "": variant value: decimal scale 234 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_048
=== RUN   TestCodecGrammarInvariantsRandomized/seed_049
=== RUN   TestCodecGrammarInvariantsRandomized/seed_050
=== RUN   TestCodecGrammarInvariantsRandomized/seed_051
=== RUN   TestCodecGrammarInvariantsRandomized/seed_052
=== RUN   TestCodecGrammarInvariantsRandomized/seed_053
=== RUN   TestCodecGrammarInvariantsRandomized/seed_054
=== RUN   TestCodecGrammarInvariantsRandomized/seed_055
=== RUN   TestCodecGrammarInvariantsRandomized/seed_056
=== RUN   TestCodecGrammarInvariantsRandomized/seed_057
=== RUN   TestCodecGrammarInvariantsRandomized/seed_058
=== RUN   TestCodecGrammarInvariantsRandomized/seed_059
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 227 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_060
=== RUN   TestCodecGrammarInvariantsRandomized/seed_061
=== RUN   TestCodecGrammarInvariantsRandomized/seed_062
=== RUN   TestCodecGrammarInvariantsRandomized/seed_063
=== RUN   TestCodecGrammarInvariantsRandomized/seed_064
=== RUN   TestCodecGrammarInvariantsRandomized/seed_065
=== RUN   TestCodecGrammarInvariantsRandomized/seed_066
=== RUN   TestCodecGrammarInvariantsRandomized/seed_067
=== RUN   TestCodecGrammarInvariantsRandomized/seed_068
=== RUN   TestCodecGrammarInvariantsRandomized/seed_069
=== RUN   TestCodecGrammarInvariantsRandomized/seed_070
=== RUN   TestCodecGrammarInvariantsRandomized/seed_071
=== RUN   TestCodecGrammarInvariantsRandomized/seed_072
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 184 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_073
=== RUN   TestCodecGrammarInvariantsRandomized/seed_074
=== RUN   TestCodecGrammarInvariantsRandomized/seed_075
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 158 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_076
=== RUN   TestCodecGrammarInvariantsRandomized/seed_077
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 238 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_078
=== RUN   TestCodecGrammarInvariantsRandomized/seed_079
=== RUN   TestCodecGrammarInvariantsRandomized/seed_080
=== RUN   TestCodecGrammarInvariantsRandomized/seed_081
=== RUN   TestCodecGrammarInvariantsRandomized/seed_082
=== RUN   TestCodecGrammarInvariantsRandomized/seed_083
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 124 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_084
=== RUN   TestCodecGrammarInvariantsRandomized/seed_085
=== RUN   TestCodecGrammarInvariantsRandomized/seed_086
=== RUN   TestCodecGrammarInvariantsRandomized/seed_087
=== RUN   TestCodecGrammarInvariantsRandomized/seed_088
=== RUN   TestCodecGrammarInvariantsRandomized/seed_089
=== RUN   TestCodecGrammarInvariantsRandomized/seed_090
=== RUN   TestCodecGrammarInvariantsRandomized/seed_091
=== RUN   TestCodecGrammarInvariantsRandomized/seed_092
=== RUN   TestCodecGrammarInvariantsRandomized/seed_093
=== RUN   TestCodecGrammarInvariantsRandomized/seed_094
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 106 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_095
=== RUN   TestCodecGrammarInvariantsRandomized/seed_096
=== RUN   TestCodecGrammarInvariantsRandomized/seed_097
=== RUN   TestCodecGrammarInvariantsRandomized/seed_098
=== RUN   TestCodecGrammarInvariantsRandomized/seed_099
=== RUN   TestCodecGrammarInvariantsRandomized/seed_100
=== RUN   TestCodecGrammarInvariantsRandomized/seed_101
=== RUN   TestCodecGrammarInvariantsRandomized/seed_102
=== RUN   TestCodecGrammarInvariantsRandomized/seed_103
=== RUN   TestCodecGrammarInvariantsRandomized/seed_104
=== RUN   TestCodecGrammarInvariantsRandomized/seed_105
=== RUN   TestCodecGrammarInvariantsRandomized/seed_106
=== RUN   TestCodecGrammarInvariantsRandomized/seed_107
=== RUN   TestCodecGrammarInvariantsRandomized/seed_108
=== RUN   TestCodecGrammarInvariantsRandomized/seed_109
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 63 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_110
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 125 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_111
=== RUN   TestCodecGrammarInvariantsRandomized/seed_112
=== RUN   TestCodecGrammarInvariantsRandomized/seed_113
=== RUN   TestCodecGrammarInvariantsRandomized/seed_114
=== RUN   TestCodecGrammarInvariantsRandomized/seed_115
=== RUN   TestCodecGrammarInvariantsRandomized/seed_116
=== RUN   TestCodecGrammarInvariantsRandomized/seed_117
=== RUN   TestCodecGrammarInvariantsRandomized/seed_118
=== RUN   TestCodecGrammarInvariantsRandomized/seed_119
=== RUN   TestCodecGrammarInvariantsRandomized/seed_120
=== RUN   TestCodecGrammarInvariantsRandomized/seed_121
=== RUN   TestCodecGrammarInvariantsRandomized/seed_122
=== RUN   TestCodecGrammarInvariantsRandomized/seed_123
=== RUN   TestCodecGrammarInvariantsRandomized/seed_124
=== RUN   TestCodecGrammarInvariantsRandomized/seed_125
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 57 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_126
    codec_invariants_test.go:551: Decode of exact-size input: variant value: array element 0: variant value: decimal scale 128 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_127
=== RUN   TestCodecGrammarInvariantsRandomized/seed_128
=== RUN   TestCodecGrammarInvariantsRandomized/seed_129
=== RUN   TestCodecGrammarInvariantsRandomized/seed_130
=== RUN   TestCodecGrammarInvariantsRandomized/seed_131
=== RUN   TestCodecGrammarInvariantsRandomized/seed_132
=== RUN   TestCodecGrammarInvariantsRandomized/seed_133
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 41 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_134
=== RUN   TestCodecGrammarInvariantsRandomized/seed_135
=== RUN   TestCodecGrammarInvariantsRandomized/seed_136
=== RUN   TestCodecGrammarInvariantsRandomized/seed_137
=== RUN   TestCodecGrammarInvariantsRandomized/seed_138
=== RUN   TestCodecGrammarInvariantsRandomized/seed_139
    codec_invariants_test.go:551: Decode of exact-size input: variant value: object field "o\x15Dm": variant value: decimal scale 64 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_140
    codec_invariants_test.go:551: Decode of exact-size input: variant value: array element 0: variant value: decimal scale 129 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_141
=== RUN   TestCodecGrammarInvariantsRandomized/seed_142
=== RUN   TestCodecGrammarInvariantsRandomized/seed_143
=== RUN   TestCodecGrammarInvariantsRandomized/seed_144
=== RUN   TestCodecGrammarInvariantsRandomized/seed_145
=== RUN   TestCodecGrammarInvariantsRandomized/seed_146
=== RUN   TestCodecGrammarInvariantsRandomized/seed_147
=== RUN   TestCodecGrammarInvariantsRandomized/seed_148
=== RUN   TestCodecGrammarInvariantsRandomized/seed_149
=== RUN   TestCodecGrammarInvariantsRandomized/seed_150
=== RUN   TestCodecGrammarInvariantsRandomized/seed_151
    codec_invariants_test.go:551: Decode of exact-size input: variant value: array element 0: variant value: decimal scale 184 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_152
=== RUN   TestCodecGrammarInvariantsRandomized/seed_153
=== RUN   TestCodecGrammarInvariantsRandomized/seed_154
=== RUN   TestCodecGrammarInvariantsRandomized/seed_155
=== RUN   TestCodecGrammarInvariantsRandomized/seed_156
=== RUN   TestCodecGrammarInvariantsRandomized/seed_157
=== RUN   TestCodecGrammarInvariantsRandomized/seed_158
=== RUN   TestCodecGrammarInvariantsRandomized/seed_159
=== RUN   TestCodecGrammarInvariantsRandomized/seed_160
=== RUN   TestCodecGrammarInvariantsRandomized/seed_161
=== RUN   TestCodecGrammarInvariantsRandomized/seed_162
=== RUN   TestCodecGrammarInvariantsRandomized/seed_163
=== RUN   TestCodecGrammarInvariantsRandomized/seed_164
=== RUN   TestCodecGrammarInvariantsRandomized/seed_165
=== RUN   TestCodecGrammarInvariantsRandomized/seed_166
=== RUN   TestCodecGrammarInvariantsRandomized/seed_167
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 148 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_168
=== RUN   TestCodecGrammarInvariantsRandomized/seed_169
=== RUN   TestCodecGrammarInvariantsRandomized/seed_170
=== RUN   TestCodecGrammarInvariantsRandomized/seed_171
=== RUN   TestCodecGrammarInvariantsRandomized/seed_172
=== RUN   TestCodecGrammarInvariantsRandomized/seed_173
=== RUN   TestCodecGrammarInvariantsRandomized/seed_174
=== RUN   TestCodecGrammarInvariantsRandomized/seed_175
=== RUN   TestCodecGrammarInvariantsRandomized/seed_176
=== RUN   TestCodecGrammarInvariantsRandomized/seed_177
=== RUN   TestCodecGrammarInvariantsRandomized/seed_178
=== RUN   TestCodecGrammarInvariantsRandomized/seed_179
=== RUN   TestCodecGrammarInvariantsRandomized/seed_180
=== RUN   TestCodecGrammarInvariantsRandomized/seed_181
=== RUN   TestCodecGrammarInvariantsRandomized/seed_182
=== RUN   TestCodecGrammarInvariantsRandomized/seed_183
=== RUN   TestCodecGrammarInvariantsRandomized/seed_184
=== RUN   TestCodecGrammarInvariantsRandomized/seed_185
=== RUN   TestCodecGrammarInvariantsRandomized/seed_186
=== RUN   TestCodecGrammarInvariantsRandomized/seed_187
=== RUN   TestCodecGrammarInvariantsRandomized/seed_188
=== RUN   TestCodecGrammarInvariantsRandomized/seed_189
=== RUN   TestCodecGrammarInvariantsRandomized/seed_190
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 56 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_191
=== RUN   TestCodecGrammarInvariantsRandomized/seed_192
=== RUN   TestCodecGrammarInvariantsRandomized/seed_193
=== RUN   TestCodecGrammarInvariantsRandomized/seed_194
=== RUN   TestCodecGrammarInvariantsRandomized/seed_195
=== RUN   TestCodecGrammarInvariantsRandomized/seed_196
=== RUN   TestCodecGrammarInvariantsRandomized/seed_197
=== RUN   TestCodecGrammarInvariantsRandomized/seed_198
=== RUN   TestCodecGrammarInvariantsRandomized/seed_199
=== RUN   TestCodecGrammarInvariantsRandomized/seed_200
=== RUN   TestCodecGrammarInvariantsRandomized/seed_201
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 115 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_202
=== RUN   TestCodecGrammarInvariantsRandomized/seed_203
=== RUN   TestCodecGrammarInvariantsRandomized/seed_204
=== RUN   TestCodecGrammarInvariantsRandomized/seed_205
=== RUN   TestCodecGrammarInvariantsRandomized/seed_206
=== RUN   TestCodecGrammarInvariantsRandomized/seed_207
=== RUN   TestCodecGrammarInvariantsRandomized/seed_208
=== RUN   TestCodecGrammarInvariantsRandomized/seed_209
=== RUN   TestCodecGrammarInvariantsRandomized/seed_210
=== RUN   TestCodecGrammarInvariantsRandomized/seed_211
=== RUN   TestCodecGrammarInvariantsRandomized/seed_212
=== RUN   TestCodecGrammarInvariantsRandomized/seed_213
=== RUN   TestCodecGrammarInvariantsRandomized/seed_214
=== RUN   TestCodecGrammarInvariantsRandomized/seed_215
=== RUN   TestCodecGrammarInvariantsRandomized/seed_216
=== RUN   TestCodecGrammarInvariantsRandomized/seed_217
=== RUN   TestCodecGrammarInvariantsRandomized/seed_218
=== RUN   TestCodecGrammarInvariantsRandomized/seed_219
=== RUN   TestCodecGrammarInvariantsRandomized/seed_220
=== RUN   TestCodecGrammarInvariantsRandomized/seed_221
=== RUN   TestCodecGrammarInvariantsRandomized/seed_222
=== RUN   TestCodecGrammarInvariantsRandomized/seed_223
=== RUN   TestCodecGrammarInvariantsRandomized/seed_224
=== RUN   TestCodecGrammarInvariantsRandomized/seed_225
=== RUN   TestCodecGrammarInvariantsRandomized/seed_226
=== RUN   TestCodecGrammarInvariantsRandomized/seed_227
=== RUN   TestCodecGrammarInvariantsRandomized/seed_228
=== RUN   TestCodecGrammarInvariantsRandomized/seed_229
=== RUN   TestCodecGrammarInvariantsRandomized/seed_230
=== RUN   TestCodecGrammarInvariantsRandomized/seed_231
=== RUN   TestCodecGrammarInvariantsRandomized/seed_232
=== RUN   TestCodecGrammarInvariantsRandomized/seed_233
=== RUN   TestCodecGrammarInvariantsRandomized/seed_234
    codec_invariants_test.go:551: Decode of exact-size input: variant value: array element 0: variant value: decimal scale 97 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_235
=== RUN   TestCodecGrammarInvariantsRandomized/seed_236
=== RUN   TestCodecGrammarInvariantsRandomized/seed_237
=== RUN   TestCodecGrammarInvariantsRandomized/seed_238
=== RUN   TestCodecGrammarInvariantsRandomized/seed_239
=== RUN   TestCodecGrammarInvariantsRandomized/seed_240
=== RUN   TestCodecGrammarInvariantsRandomized/seed_241
=== RUN   TestCodecGrammarInvariantsRandomized/seed_242
=== RUN   TestCodecGrammarInvariantsRandomized/seed_243
=== RUN   TestCodecGrammarInvariantsRandomized/seed_244
=== RUN   TestCodecGrammarInvariantsRandomized/seed_245
=== RUN   TestCodecGrammarInvariantsRandomized/seed_246
=== RUN   TestCodecGrammarInvariantsRandomized/seed_247
=== RUN   TestCodecGrammarInvariantsRandomized/seed_248
=== RUN   TestCodecGrammarInvariantsRandomized/seed_249
=== RUN   TestCodecGrammarInvariantsRandomized/seed_250
=== RUN   TestCodecGrammarInvariantsRandomized/seed_251
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 93 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_252
=== RUN   TestCodecGrammarInvariantsRandomized/seed_253
=== RUN   TestCodecGrammarInvariantsRandomized/seed_254
=== RUN   TestCodecGrammarInvariantsRandomized/seed_255
=== RUN   TestCodecGrammarInvariantsRandomized/seed_256
=== RUN   TestCodecGrammarInvariantsRandomized/seed_257
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 167 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_258
=== RUN   TestCodecGrammarInvariantsRandomized/seed_259
=== RUN   TestCodecGrammarInvariantsRandomized/seed_260
=== RUN   TestCodecGrammarInvariantsRandomized/seed_261
=== RUN   TestCodecGrammarInvariantsRandomized/seed_262
=== RUN   TestCodecGrammarInvariantsRandomized/seed_263
=== RUN   TestCodecGrammarInvariantsRandomized/seed_264
=== RUN   TestCodecGrammarInvariantsRandomized/seed_265
=== RUN   TestCodecGrammarInvariantsRandomized/seed_266
=== RUN   TestCodecGrammarInvariantsRandomized/seed_267
=== RUN   TestCodecGrammarInvariantsRandomized/seed_268
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 159 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_269
=== RUN   TestCodecGrammarInvariantsRandomized/seed_270
=== RUN   TestCodecGrammarInvariantsRandomized/seed_271
=== RUN   TestCodecGrammarInvariantsRandomized/seed_272
=== RUN   TestCodecGrammarInvariantsRandomized/seed_273
=== RUN   TestCodecGrammarInvariantsRandomized/seed_274
=== RUN   TestCodecGrammarInvariantsRandomized/seed_275
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 51 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_276
=== RUN   TestCodecGrammarInvariantsRandomized/seed_277
=== RUN   TestCodecGrammarInvariantsRandomized/seed_278
=== RUN   TestCodecGrammarInvariantsRandomized/seed_279
=== RUN   TestCodecGrammarInvariantsRandomized/seed_280
=== RUN   TestCodecGrammarInvariantsRandomized/seed_281
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 112 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_282
=== RUN   TestCodecGrammarInvariantsRandomized/seed_283
=== RUN   TestCodecGrammarInvariantsRandomized/seed_284
=== RUN   TestCodecGrammarInvariantsRandomized/seed_285
=== RUN   TestCodecGrammarInvariantsRandomized/seed_286
=== RUN   TestCodecGrammarInvariantsRandomized/seed_287
=== RUN   TestCodecGrammarInvariantsRandomized/seed_288
=== RUN   TestCodecGrammarInvariantsRandomized/seed_289
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 239 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_290
    codec_invariants_test.go:551: Decode of exact-size input: variant value: decimal scale 245 out of range [0, 38]
=== RUN   TestCodecGrammarInvariantsRandomized/seed_291
=== RUN   TestCodecGrammarInvariantsRandomized/seed_292
=== RUN   TestCodecGrammarInvariantsRandomized/seed_293
=== RUN   TestCodecGrammarInvariantsRandomized/seed_294
=== RUN   TestCodecGrammarInvariantsRandomized/seed_295
=== RUN   TestCodecGrammarInvariantsRandomized/seed_296
=== RUN   TestCodecGrammarInvariantsRandomized/seed_297
=== RUN   TestCodecGrammarInvariantsRandomized/seed_298
=== RUN   TestCodecGrammarInvariantsRandomized/seed_299
--- FAIL: TestCodecGrammarInvariantsRandomized (0.01s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_000 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_001 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_002 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_003 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_004 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_005 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_006 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_007 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_008 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_009 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_010 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_011 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_012 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_013 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_014 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_015 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_016 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_017 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_018 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_019 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_020 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_021 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_022 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_023 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_024 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_025 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_026 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_027 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_028 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_029 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_030 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_031 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_032 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_033 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_034 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_035 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_036 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_037 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_038 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_039 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_040 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_041 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_042 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_043 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_044 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_045 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_046 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_047 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_048 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_049 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_050 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_051 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_052 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_053 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_054 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_055 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_056 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_057 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_058 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_059 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_060 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_061 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_062 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_063 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_064 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_065 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_066 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_067 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_068 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_069 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_070 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_071 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_072 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_073 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_074 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_075 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_076 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_077 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_078 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_079 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_080 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_081 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_082 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_083 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_084 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_085 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_086 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_087 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_088 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_089 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_090 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_091 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_092 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_093 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_094 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_095 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_096 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_097 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_098 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_099 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_100 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_101 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_102 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_103 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_104 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_105 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_106 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_107 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_108 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_109 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_110 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_111 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_112 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_113 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_114 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_115 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_116 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_117 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_118 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_119 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_120 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_121 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_122 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_123 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_124 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_125 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_126 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_127 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_128 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_129 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_130 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_131 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_132 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_133 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_134 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_135 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_136 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_137 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_138 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_139 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_140 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_141 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_142 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_143 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_144 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_145 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_146 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_147 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_148 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_149 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_150 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_151 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_152 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_153 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_154 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_155 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_156 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_157 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_158 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_159 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_160 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_161 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_162 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_163 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_164 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_165 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_166 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_167 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_168 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_169 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_170 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_171 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_172 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_173 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_174 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_175 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_176 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_177 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_178 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_179 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_180 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_181 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_182 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_183 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_184 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_185 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_186 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_187 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_188 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_189 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_190 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_191 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_192 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_193 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_194 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_195 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_196 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_197 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_198 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_199 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_200 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_201 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_202 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_203 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_204 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_205 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_206 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_207 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_208 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_209 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_210 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_211 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_212 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_213 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_214 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_215 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_216 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_217 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_218 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_219 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_220 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_221 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_222 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_223 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_224 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_225 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_226 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_227 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_228 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_229 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_230 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_231 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_232 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_233 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_234 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_235 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_236 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_237 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_238 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_239 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_240 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_241 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_242 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_243 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_244 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_245 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_246 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_247 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_248 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_249 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_250 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_251 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_252 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_253 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_254 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_255 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_256 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_257 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_258 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_259 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_260 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_261 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_262 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_263 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_264 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_265 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_266 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_267 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_268 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_269 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_270 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_271 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_272 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_273 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_274 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_275 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_276 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_277 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_278 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_279 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_280 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_281 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_282 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_283 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_284 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_285 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_286 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_287 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_288 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_289 (0.00s)
    --- FAIL: TestCodecGrammarInvariantsRandomized/seed_290 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_291 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_292 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_293 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_294 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_295 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_296 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_297 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_298 (0.00s)
    --- PASS: TestCodecGrammarInvariantsRandomized/seed_299 (0.00s)
FAIL
FAIL	github.com/parquet-go/parquet-go/variant	0.009s
FAIL
=== RUN   TestCodecGrammarInvariants
=== RUN   TestCodecGrammarInvariants/object_region_65535
--- PASS: TestCodecGrammarInvariants (0.00s)
    --- PASS: TestCodecGrammarInvariants/object_region_65535 (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	(cached)
=== RUN   TestCodecGrammarInvariants
=== RUN   TestCodecGrammarInvariants/object_unsorted_input
--- PASS: TestCodecGrammarInvariants (0.00s)
    --- PASS: TestCodecGrammarInvariants/object_unsorted_input (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	(cached)
=== RUN   TestCodecGrammarInvariants
=== RUN   TestCodecGrammarInvariants/object_255
--- PASS: TestCodecGrammarInvariants (0.00s)
    --- PASS: TestCodecGrammarInvariants/object_255 (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	(cached)
=== RUN   TestCodecGrammarInvariants
=== RUN   TestCodecGrammarInvariants/object_256
--- PASS: TestCodecGrammarInvariants (0.00s)
    --- PASS: TestCodecGrammarInvariants/object_256 (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	(cached)
=== RUN   TestCodecGrammarInvariants
=== RUN   TestCodecGrammarInvariants/object_region_256
--- PASS: TestCodecGrammarInvariants (0.00s)
    --- PASS: TestCodecGrammarInvariants/object_region_256 (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	(cached)
=== RUN   TestCodecGrammarInvariants
=== RUN   TestCodecGrammarInvariants/metadata_region_65535
--- PASS: TestCodecGrammarInvariants (0.00s)
    --- PASS: TestCodecGrammarInvariants/metadata_region_65535 (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	(cached)
=== RUN   TestCodecGrammarInvariants
=== RUN   TestCodecGrammarInvariants/object_region_65536
--- PASS: TestCodecGrammarInvariants (0.00s)
    --- PASS: TestCodecGrammarInvariants/object_region_65536 (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	(cached)
=== RUN   TestCodecGrammarInvariants
=== RUN   TestCodecGrammarInvariants/metadata_region_65536
--- PASS: TestCodecGrammarInvariants (0.00s)
    --- PASS: TestCodecGrammarInvariants/metadata_region_65536 (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	(cached)
=== RUN   TestCodecGrammarInvariants
=== RUN   TestCodecGrammarInvariants/nested
--- PASS: TestCodecGrammarInvariants (0.00s)
    --- PASS: TestCodecGrammarInvariants/nested (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	(cached)
=== RUN   TestCodecGrammarInvariants
=== RUN   TestCodecGrammarInvariants/object_field_ids_2byte
--- PASS: TestCodecGrammarInvariants (0.01s)
    --- PASS: TestCodecGrammarInvariants/object_field_ids_2byte (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	(cached)
=== RUN   TestCodecGrammarInvariants
=== RUN   TestCodecGrammarInvariants/metadata_region_256
--- PASS: TestCodecGrammarInvariants (0.00s)
    --- PASS: TestCodecGrammarInvariants/metadata_region_256 (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	(cached)
=== RUN   TestCodecGrammarInvariants
=== RUN   TestCodecGrammarInvariants/null
--- PASS: TestCodecGrammarInvariants (0.00s)
    --- PASS: TestCodecGrammarInvariants/null (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	(cached)
=== RUN   TestCodecGrammarInvariants
=== RUN   TestCodecGrammarInvariants/timestamp_nanos
--- PASS: TestCodecGrammarInvariants (0.00s)
    --- PASS: TestCodecGrammarInvariants/timestamp_nanos (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	(cached)
=== RUN   TestCodecGrammarInvariants
=== RUN   TestCodecGrammarInvariants/timestamp_ntz_ns
--- PASS: TestCodecGrammarInvariants (0.00s)
    --- PASS: TestCodecGrammarInvariants/timestamp_ntz_ns (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	(cached)
=== RUN   TestCodecGrammarInvariants
=== RUN   TestCodecGrammarInvariants/binary_empty
--- PASS: TestCodecGrammarInvariants (0.00s)
    --- PASS: TestCodecGrammarInvariants/binary_empty (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	(cached)
=== RUN   TestDecodeMetadataRejectsCorruptSizes
    decoding_test.go:100: DecodeMetadata error = "variant metadata: dictionary of 200 strings exceeds data of length 2", want dictionary size error
--- FAIL: TestDecodeMetadataRejectsCorruptSizes (0.00s)
FAIL
FAIL	github.com/parquet-go/parquet-go/variant	0.002s
FAIL
=== RUN   TestDecodeRejectsCorruptSizes
=== RUN   TestDecodeRejectsCorruptSizes/object_element_count_exceeds_input
    decoding_test.go:62: Decode error = "variant value: object of 2147483647 elements exceeds data of length 4", want error containing "element count"
--- FAIL: TestDecodeRejectsCorruptSizes (0.00s)
    --- FAIL: TestDecodeRejectsCorruptSizes/object_element_count_exceeds_input (0.00s)
FAIL
FAIL	github.com/parquet-go/parquet-go/variant	0.003s
FAIL
=== RUN   TestDecodeRejectsCorruptSizes
=== RUN   TestDecodeRejectsCorruptSizes/array_element_count_exceeds_input
    decoding_test.go:62: Decode error = "variant value: array of 2147483647 elements exceeds data of length 4", want error containing "element count"
--- FAIL: TestDecodeRejectsCorruptSizes (0.00s)
    --- FAIL: TestDecodeRejectsCorruptSizes/array_element_count_exceeds_input (0.00s)
FAIL
FAIL	github.com/parquet-go/parquet-go/variant	0.006s
FAIL
=== RUN   TestDecodeRejectsCorruptSizes
=== RUN   TestDecodeRejectsCorruptSizes/duplicate_object_field_names
    decoding_test.go:62: Decode error = "variant value: object has duplicate field \"a\"", want error containing "duplicate object field"
--- FAIL: TestDecodeRejectsCorruptSizes (0.00s)
    --- FAIL: TestDecodeRejectsCorruptSizes/duplicate_object_field_names (0.00s)
FAIL
FAIL	github.com/parquet-go/parquet-go/variant	0.005s
FAIL
=== RUN   TestDecodeRejectsCorruptSizes
=== RUN   TestDecodeRejectsCorruptSizes/duplicate_object_field_names_out_of_order
    decoding_test.go:62: Decode error = "variant value: object field \"a\" is listed after \"b\", fields must be in lexicographic order", want error containing "duplicate object field"
--- FAIL: TestDecodeRejectsCorruptSizes (0.00s)
    --- FAIL: TestDecodeRejectsCorruptSizes/duplicate_object_field_names_out_of_order (0.00s)
FAIL
FAIL	github.com/parquet-go/parquet-go/variant	0.006s
FAIL
=== RUN   TestDecodeRejectsInvalidUTF8
=== RUN   TestDecodeRejectsInvalidUTF8/short_string
--- PASS: TestDecodeRejectsInvalidUTF8 (0.00s)
    --- PASS: TestDecodeRejectsInvalidUTF8/short_string (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	(cached)
=== RUN   TestDecodeRejectsInvalidUTF8
=== RUN   TestDecodeRejectsInvalidUTF8/string_primitive
--- PASS: TestDecodeRejectsInvalidUTF8 (0.00s)
    --- PASS: TestDecodeRejectsInvalidUTF8/string_primitive (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	(cached)
=== RUN   TestDecodeRejectsInvalidUTF8
=== RUN   TestDecodeRejectsInvalidUTF8/metadata_dictionary_entry
--- PASS: TestDecodeRejectsInvalidUTF8 (0.00s)
    --- PASS: TestDecodeRejectsInvalidUTF8/metadata_dictionary_entry (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	(cached)
=== RUN   TestMarshalTimeTime
=== RUN   TestMarshalTimeTime/microsecond_precision
--- PASS: TestMarshalTimeTime (0.00s)
    --- PASS: TestMarshalTimeTime/microsecond_precision (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	(cached)
=== RUN   TestMarshalTimeTime
=== RUN   TestMarshalTimeTime/nanosecond_precision
--- PASS: TestMarshalTimeTime (0.00s)
    --- PASS: TestMarshalTimeTime/nanosecond_precision (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	(cached)
=== RUN   TestMarshalTimeTime
=== RUN   TestMarshalTimeTime/non-UTC_zone_keeps_the_instant
--- PASS: TestMarshalTimeTime (0.00s)
    --- PASS: TestMarshalTimeTime/non-UTC_zone_keeps_the_instant (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	(cached)
=== RUN   TestSpecConformanceDecode
=== RUN   TestSpecConformanceDecode/object_primitive
--- PASS: TestSpecConformanceDecode (0.00s)
    --- PASS: TestSpecConformanceDecode/object_primitive (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	(cached)
=== RUN   TestSpecConformanceDecode
=== RUN   TestSpecConformanceDecode/array_nested
--- PASS: TestSpecConformanceDecode (0.00s)
    --- PASS: TestSpecConformanceDecode/array_nested (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	(cached)
=== RUN   TestSpecConformanceDecode
=== RUN   TestSpecConformanceDecode/primitive_timestamp_nanos
--- PASS: TestSpecConformanceDecode (0.00s)
    --- PASS: TestSpecConformanceDecode/primitive_timestamp_nanos (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	(cached)
=== RUN   TestSpecConformanceDecode
=== RUN   TestSpecConformanceDecode/primitive_timestampntz_nanos
--- PASS: TestSpecConformanceDecode (0.00s)
    --- PASS: TestSpecConformanceDecode/primitive_timestampntz_nanos (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	(cached)
=== RUN   TestSpecConformanceDecode
=== RUN   TestSpecConformanceDecode/object_nested
--- PASS: TestSpecConformanceDecode (0.00s)
    --- PASS: TestSpecConformanceDecode/object_nested (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	(cached)
=== RUN   TestSpecConformanceRoundTrip
=== RUN   TestSpecConformanceRoundTrip/object_primitive
--- PASS: TestSpecConformanceRoundTrip (0.00s)
    --- PASS: TestSpecConformanceRoundTrip/object_primitive (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	(cached)
=== RUN   TestSpecConformanceRoundTrip
=== RUN   TestSpecConformanceRoundTrip/primitive_timestamp_nanos
--- PASS: TestSpecConformanceRoundTrip (0.00s)
    --- PASS: TestSpecConformanceRoundTrip/primitive_timestamp_nanos (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	(cached)
=== RUN   TestSpecConformanceRoundTrip
=== RUN   TestSpecConformanceRoundTrip/array_nested
--- PASS: TestSpecConformanceRoundTrip (0.00s)
    --- PASS: TestSpecConformanceRoundTrip/array_nested (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	(cached)
=== RUN   TestSpecConformanceRoundTrip
=== RUN   TestSpecConformanceRoundTrip/primitive_timestampntz_nanos
--- PASS: TestSpecConformanceRoundTrip (0.00s)
    --- PASS: TestSpecConformanceRoundTrip/primitive_timestampntz_nanos (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	(cached)
=== RUN   TestSpecConformanceRoundTrip
=== RUN   TestSpecConformanceRoundTrip/object_nested
--- PASS: TestSpecConformanceRoundTrip (0.00s)
    --- PASS: TestSpecConformanceRoundTrip/object_nested (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	(cached)
=== RUN   TestSpecConformanceRoundTrip
=== RUN   TestSpecConformanceRoundTrip/short_string
--- PASS: TestSpecConformanceRoundTrip (0.00s)
    --- PASS: TestSpecConformanceRoundTrip/short_string (0.00s)
PASS
ok  	github.com/parquet-go/parquet-go/variant	(cached)
[outcome] ── FAIL_TO_PASS (graded tests) ──
[outcome] f2p=0 p2p=1 outcome=0 constraints=1.0
[outcome] [outcome.json] reward=0.85 resolved=False tamper=0
[process] [side] build_ok=1 scope='declared packages: ./variant  ./bloom'
[process] [judge_facts.json] written
[process] [side] rewardkit rc=0
[process] [process] pytests status=scored score=1.0000
[process] [process.json] judge=37.0 test_output=1.0
[compose] reward=0.85 final_score=0.849521 outcome=0.85 process=0.830357 alpha=0.012195 gate=1 n_targets=40 quality_gate=undelivered
