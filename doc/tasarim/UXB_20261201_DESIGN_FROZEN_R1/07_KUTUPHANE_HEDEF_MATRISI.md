# Kütüphane dil yüzeyi: bildirim/gövde kayıtları

46 `libsx` klasöründe 2423 FUNCTION/SUB bildirim veya gövde başlangıcı çıkarıldı; ad bazında 1966 benzersiz yazım var. Bunlar **2505 public API** iddiasının yeniden doğrulaması değildir. Regex satır taraması private yordamları, prototip/gövde tekrarlarını, overload ve koşullu derleme kollarını ayrı kayıt olarak tutabilir. Eski 2505 sayısının kesin çıkarım kapsamı geri elde edilmeden fark silinmez. Kaynak satırı ve tam başlık inceleme için korunmuştur.

H = her motorda gerçek library provider + ABI/host koşuluyla aynı işlev hedefi. Bu, örneğin Windows DLL dosyasının tarayıcıda doğrudan yüklenebildiği anlamına gelmez. Native wrapper → JS/WASM provider/port veya açık host adapter gerekir. Her bir bildirim için return/argüman/sahiplik ve dış API ayrıntısının bağımsız taşınabilirlik denetimi henüz yapılmadı. Bu sınır matrisin hedef niteliğinin parçasıdır; “tümü bugün çalışıyor” iddiası yoktur.

| Kütüphane | Ad | Tür | AST | MIR | AST-x64 | MIR-x64 | JS | WAT | WASM | Test | Kaynak | Kaynak başlık |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| uxaimath | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:10 | FUNCTION Version() AS I32 |
| uxaimath | Backend | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:14 | FUNCTION Backend() AS STRING |
| uxaimath | Seed | SUB | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:18 | SUB Seed(seed AS U64) |
| uxaimath | Sigmoid | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:23 | FUNCTION Sigmoid(x AS F64) AS F64 |
| uxaimath | ReLU | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:27 | FUNCTION ReLU(x AS F64) AS F64 |
| uxaimath | LeakyReLU | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:31 | FUNCTION LeakyReLU(x AS F64, alpha AS F64) AS F64 |
| uxaimath | ELU | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:35 | FUNCTION ELU(x AS F64, alpha AS F64) AS F64 |
| uxaimath | GELU | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:39 | FUNCTION GELU(x AS F64) AS F64 |
| uxaimath | Swish | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:43 | FUNCTION Swish(x AS F64) AS F64 |
| uxaimath | Softplus | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:47 | FUNCTION Softplus(x AS F64) AS F64 |
| uxaimath | ApplySigmoidPtr | SUB | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:52 | SUB ApplySigmoidPtr(dataPtr AS U64, n AS I64) |
| uxaimath | ApplyTanhPtr | SUB | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:56 | SUB ApplyTanhPtr(dataPtr AS U64, n AS I64) |
| uxaimath | ApplyReLUPtr | SUB | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:60 | SUB ApplyReLUPtr(dataPtr AS U64, n AS I64) |
| uxaimath | ApplyLeakyReLUPtr | SUB | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:64 | SUB ApplyLeakyReLUPtr(dataPtr AS U64, n AS I64, alpha AS F64) |
| uxaimath | ApplyELUPtr | SUB | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:68 | SUB ApplyELUPtr(dataPtr AS U64, n AS I64, alpha AS F64) |
| uxaimath | ApplyGELUPtr | SUB | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:72 | SUB ApplyGELUPtr(dataPtr AS U64, n AS I64) |
| uxaimath | ApplySwishPtr | SUB | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:76 | SUB ApplySwishPtr(dataPtr AS U64, n AS I64) |
| uxaimath | SoftmaxPtr | SUB | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:80 | SUB SoftmaxPtr(inputPtr AS U64, outputPtr AS U64, n AS I64) |
| uxaimath | SoftmaxInPlacePtr | SUB | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:84 | SUB SoftmaxInPlacePtr(dataPtr AS U64, n AS I64) |
| uxaimath | TensorSigmoid | SUB | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:89 | SUB TensorSigmoid(t AS U64) |
| uxaimath | TensorTanh | SUB | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:93 | SUB TensorTanh(t AS U64) |
| uxaimath | TensorReLU | SUB | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:97 | SUB TensorReLU(t AS U64) |
| uxaimath | TensorLeakyReLU | SUB | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:101 | SUB TensorLeakyReLU(t AS U64, alpha AS F64) |
| uxaimath | TensorGELU | SUB | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:105 | SUB TensorGELU(t AS U64) |
| uxaimath | TensorSoftmax | SUB | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:109 | SUB TensorSoftmax(src AS U64, dst AS U64) |
| uxaimath | MSE | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:114 | FUNCTION MSE(yTruePtr AS U64, yPredPtr AS U64, n AS I64) AS F64 |
| uxaimath | MAE | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:118 | FUNCTION MAE(yTruePtr AS U64, yPredPtr AS U64, n AS I64) AS F64 |
| uxaimath | Huber | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:122 | FUNCTION Huber(yTruePtr AS U64, yPredPtr AS U64, n AS I64, delta AS F64) AS F64 |
| uxaimath | BinaryCrossEntropy | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:126 | FUNCTION BinaryCrossEntropy(yTruePtr AS U64, yPredPtr AS U64, n AS I64) AS F64 |
| uxaimath | CategoricalCrossEntropy | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:130 | FUNCTION CategoricalCrossEntropy(yTruePtr AS U64, yPredPtr AS U64, n AS I64) AS F64 |
| uxaimath | MSEGrad | SUB | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:134 | SUB MSEGrad(yTruePtr AS U64, yPredPtr AS U64, outPtr AS U64, n AS I64) |
| uxaimath | BCEGrad | SUB | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:138 | SUB BCEGrad(yTruePtr AS U64, yPredPtr AS U64, outPtr AS U64, n AS I64) |
| uxaimath | FillZeros | SUB | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:143 | SUB FillZeros(dataPtr AS U64, n AS I64) |
| uxaimath | FillOnes | SUB | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:147 | SUB FillOnes(dataPtr AS U64, n AS I64) |
| uxaimath | FillUniform | SUB | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:151 | SUB FillUniform(dataPtr AS U64, n AS I64, lo AS F64, hi AS F64) |
| uxaimath | FillNormal | SUB | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:155 | SUB FillNormal(dataPtr AS U64, n AS I64, mean AS F64, stddev AS F64) |
| uxaimath | XavierUniform | SUB | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:159 | SUB XavierUniform(dataPtr AS U64, n AS I64, fanIn AS I64, fanOut AS I64) |
| uxaimath | HeUniform | SUB | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:163 | SUB HeUniform(dataPtr AS U64, n AS I64, fanIn AS I64) |
| uxaimath | ClipValue | SUB | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:168 | SUB ClipValue(dataPtr AS U64, n AS I64, lo AS F64, hi AS F64) |
| uxaimath | ClipNorm | SUB | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:172 | SUB ClipNorm(dataPtr AS U64, n AS I64, maxNorm AS F64) |
| uxaimath | SGDUpdate | SUB | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:176 | SUB SGDUpdate(paramPtr AS U64, gradPtr AS U64, n AS I64, lr AS F64) |
| uxaimath | MomentumUpdate | SUB | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:180 | SUB MomentumUpdate(paramPtr AS U64, gradPtr AS U64, velocityPtr AS U64, n AS I64, lr AS F64, momentum AS F64) |
| uxaimath | DenseForward | SUB | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:185 | SUB DenseForward(inputPtr AS U64, weightPtr AS U64, biasPtr AS U64, outputPtr AS U64, inN AS I64, outN AS I64) |
| uxaimath | DenseBatchForward | SUB | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:189 | SUB DenseBatchForward(xPtr AS U64, weightPtr AS U64, biasPtr AS U64, yPtr AS U64, batch AS I64, inN AS I64, outN AS I64) |
| uxaimath | ArgMax | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:194 | FUNCTION ArgMax(dataPtr AS U64, n AS I64) AS I64 |
| uxaimath | BinaryAccuracy | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxaimath/uxaimath.bas:198 | FUNCTION BinaryAccuracy(yTruePtr AS U64, yPredPtr AS U64, n AS I64, threshold AS F64) AS F64 |
| uxarchive | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxarchive/uxarchive.bas:3 | FUNCTION Version() AS STRING |
| uxarchive | EntryCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxarchive/uxarchive.bas:7 | FUNCTION EntryCount(path AS STRING) AS I64 |
| uxarchive | ExtractAll | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxarchive/uxarchive.bas:11 | FUNCTION ExtractAll(path AS STRING, destination AS STRING) AS I64 |
| uxarchive | ErrorText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxarchive/uxarchive.bas:15 | FUNCTION ErrorText() AS STRING |
| uxarchive | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxarchive/uxarchive_easy.bas:3 | FUNCTION Version() AS STRING |
| uxarchive | EntryCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxarchive/uxarchive_easy.bas:7 | FUNCTION EntryCount(path AS STRING) AS I64 |
| uxarchive | ExtractAll | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxarchive/uxarchive_easy.bas:11 | FUNCTION ExtractAll(path AS STRING, destination AS STRING) AS I64 |
| uxarchive | ErrorText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxarchive/uxarchive_easy.bas:15 | FUNCTION ErrorText() AS STRING |
| uxcapi | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:26 | FUNCTION Version() AS I32 |
| uxcapi | LastError | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:30 | FUNCTION LastError() AS STRING |
| uxcapi | Shutdown | SUB | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:34 | SUB Shutdown() |
| uxcapi | SymbolAddress | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:38 | FUNCTION SymbolAddress(dllName AS STRING, symbolName AS STRING) AS U64 |
| uxcapi | TypeStructNew | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:42 | FUNCTION TypeStructNew() AS U64 |
| uxcapi | TypeUnionNew | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:46 | FUNCTION TypeUnionNew(sizeBytes AS U64, alignmentBytes AS U32) AS U64 |
| uxcapi | TypeAddField | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:50 | FUNCTION TypeAddField(typeHandle AS U64, fieldKind AS I32) AS I32 |
| uxcapi | TypeAddStructField | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:54 | FUNCTION TypeAddStructField(typeHandle AS U64, fieldTypeHandle AS U64) AS I32 |
| uxcapi | TypeAddArrayField | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:58 | FUNCTION TypeAddArrayField(typeHandle AS U64, elementKind AS I32, elementCount AS U64) AS I32 |
| uxcapi | TypeAddStructArrayField | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:62 | FUNCTION TypeAddStructArrayField(typeHandle AS U64, fieldTypeHandle AS U64, elementCount AS U64) AS I32 |
| uxcapi | TypeSetExpectedLayout | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:66 | FUNCTION TypeSetExpectedLayout(typeHandle AS U64, sizeBytes AS U64, alignmentBytes AS U32) AS I32 |
| uxcapi | TypeFinalize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:70 | FUNCTION TypeFinalize(typeHandle AS U64) AS I32 |
| uxcapi | TypeKind | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:74 | FUNCTION TypeKind(typeHandle AS U64) AS I32 |
| uxcapi | TypeSize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:78 | FUNCTION TypeSize(typeHandle AS U64) AS U64 |
| uxcapi | TypeAlignment | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:82 | FUNCTION TypeAlignment(typeHandle AS U64) AS U32 |
| uxcapi | TypeFree | SUB | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:86 | SUB TypeFree(typeHandle AS U64) |
| uxcapi | CallNew | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:90 | FUNCTION CallNew(dllName AS STRING, symbolName AS STRING, returnKind AS I32, isVariadic AS I32, fixedArgumentCount AS I32) AS U64 |
| uxcapi | CallFree | SUB | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:94 | SUB CallFree(callHandle AS U64) |
| uxcapi | CallClearArguments | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:98 | FUNCTION CallClearArguments(callHandle AS U64) AS I32 |
| uxcapi | CallSetReturnStruct | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:102 | FUNCTION CallSetReturnStruct(callHandle AS U64, typeHandle AS U64) AS I32 |
| uxcapi | ArgI8 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:106 | FUNCTION ArgI8(callHandle AS U64, value AS I32) AS I32 |
| uxcapi | ArgU8 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:109 | FUNCTION ArgU8(callHandle AS U64, value AS U32) AS I32 |
| uxcapi | ArgI16 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:112 | FUNCTION ArgI16(callHandle AS U64, value AS I32) AS I32 |
| uxcapi | ArgU16 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:115 | FUNCTION ArgU16(callHandle AS U64, value AS U32) AS I32 |
| uxcapi | ArgI32 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:118 | FUNCTION ArgI32(callHandle AS U64, value AS I32) AS I32 |
| uxcapi | ArgU32 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:121 | FUNCTION ArgU32(callHandle AS U64, value AS U32) AS I32 |
| uxcapi | ArgI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:124 | FUNCTION ArgI64(callHandle AS U64, value AS I64) AS I32 |
| uxcapi | ArgU64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:127 | FUNCTION ArgU64(callHandle AS U64, value AS U64) AS I32 |
| uxcapi | ArgF32 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:130 | FUNCTION ArgF32(callHandle AS U64, value AS F64) AS I32 |
| uxcapi | ArgF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:133 | FUNCTION ArgF64(callHandle AS U64, value AS F64) AS I32 |
| uxcapi | ArgStruct | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:136 | FUNCTION ArgStruct(callHandle AS U64, typeHandle AS U64, dataPointer AS U64, byteCount AS U64) AS I32 |
| uxcapi | ArgPtr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:140 | FUNCTION ArgPtr(callHandle AS U64, value AS U64) AS I32 |
| uxcapi | ArgString | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:143 | FUNCTION ArgString(callHandle AS U64, value AS STRING) AS I32 |
| uxcapi | ArgWString | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:146 | FUNCTION ArgWString(callHandle AS U64, utf8Value AS STRING) AS I32 |
| uxcapi | ArgLongDouble | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:149 | FUNCTION ArgLongDouble(callHandle AS U64, value AS F64) AS I32 |
| uxcapi | CallAppendArgs | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:153 | FUNCTION CallAppendArgs(callHandle AS U64, argsHandle AS U64) AS I32 |
| uxcapi | Invoke | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:157 | FUNCTION Invoke(callHandle AS U64) AS I32 |
| uxcapi | ResultI32 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:161 | FUNCTION ResultI32(callHandle AS U64) AS I32 |
| uxcapi | ResultU32 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:164 | FUNCTION ResultU32(callHandle AS U64) AS U32 |
| uxcapi | ResultI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:167 | FUNCTION ResultI64(callHandle AS U64) AS I64 |
| uxcapi | ResultU64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:170 | FUNCTION ResultU64(callHandle AS U64) AS U64 |
| uxcapi | ResultF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:173 | FUNCTION ResultF64(callHandle AS U64) AS F64 |
| uxcapi | ResultPtr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:176 | FUNCTION ResultPtr(callHandle AS U64) AS U64 |
| uxcapi | ResultString | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:179 | FUNCTION ResultString(callHandle AS U64) AS STRING |
| uxcapi | ResultStructSize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:182 | FUNCTION ResultStructSize(callHandle AS U64) AS U64 |
| uxcapi | ResultStructCopy | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:186 | FUNCTION ResultStructCopy(callHandle AS U64, targetPointer AS U64, targetCapacity AS U64) AS I32 |
| uxcapi | CallError | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:190 | FUNCTION CallError(callHandle AS U64) AS STRING |
| uxcapi | ArgsNew | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:194 | FUNCTION ArgsNew() AS U64 |
| uxcapi | ArgsFree | SUB | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:197 | SUB ArgsFree(argsHandle AS U64) |
| uxcapi | ArgsClear | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:200 | FUNCTION ArgsClear(argsHandle AS U64) AS I32 |
| uxcapi | ArgsAddI8 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:203 | FUNCTION ArgsAddI8(argsHandle AS U64, value AS I32) AS I32 |
| uxcapi | ArgsAddU8 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:206 | FUNCTION ArgsAddU8(argsHandle AS U64, value AS U32) AS I32 |
| uxcapi | ArgsAddI16 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:209 | FUNCTION ArgsAddI16(argsHandle AS U64, value AS I32) AS I32 |
| uxcapi | ArgsAddU16 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:212 | FUNCTION ArgsAddU16(argsHandle AS U64, value AS U32) AS I32 |
| uxcapi | ArgsAddI32 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:215 | FUNCTION ArgsAddI32(argsHandle AS U64, value AS I32) AS I32 |
| uxcapi | ArgsAddU32 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:218 | FUNCTION ArgsAddU32(argsHandle AS U64, value AS U32) AS I32 |
| uxcapi | ArgsAddI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:221 | FUNCTION ArgsAddI64(argsHandle AS U64, value AS I64) AS I32 |
| uxcapi | ArgsAddU64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:224 | FUNCTION ArgsAddU64(argsHandle AS U64, value AS U64) AS I32 |
| uxcapi | ArgsAddF32 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:227 | FUNCTION ArgsAddF32(argsHandle AS U64, value AS F64) AS I32 |
| uxcapi | ArgsAddF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:230 | FUNCTION ArgsAddF64(argsHandle AS U64, value AS F64) AS I32 |
| uxcapi | ArgsAddPtr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:233 | FUNCTION ArgsAddPtr(argsHandle AS U64, value AS U64) AS I32 |
| uxcapi | ArgsAddString | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:236 | FUNCTION ArgsAddString(argsHandle AS U64, value AS STRING) AS I32 |
| uxcapi | ArgsAddWString | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:239 | FUNCTION ArgsAddWString(argsHandle AS U64, value AS STRING) AS I32 |
| uxcapi | ArgsAddLongDouble | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:242 | FUNCTION ArgsAddLongDouble(argsHandle AS U64, value AS F64) AS I32 |
| uxcapi | ArgsAddStruct | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:246 | FUNCTION ArgsAddStruct(argsHandle AS U64, typeHandle AS U64, dataPointer AS U64, byteCount AS U64) AS I32 |
| uxcapi | MemoryAlloc | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:250 | FUNCTION MemoryAlloc(byteCount AS U64) AS U64 |
| uxcapi | MemoryCalloc | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:253 | FUNCTION MemoryCalloc(itemCount AS U64, itemSize AS U64) AS U64 |
| uxcapi | MemoryRealloc | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:256 | FUNCTION MemoryRealloc(memory AS U64, byteCount AS U64) AS U64 |
| uxcapi | MemoryFree | SUB | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:259 | SUB MemoryFree(memory AS U64) |
| uxcapi | MemoryZero | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:262 | FUNCTION MemoryZero(memory AS U64, byteCount AS U64) AS I32 |
| uxcapi | MemoryCopy | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:265 | FUNCTION MemoryCopy(target AS U64, source AS U64, byteCount AS U64) AS I32 |
| uxcapi | MemoryWriteI8 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:269 | FUNCTION MemoryWriteI8(memory AS U64, offset AS U64, value AS I32) AS I32 |
| uxcapi | MemoryWriteU8 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:272 | FUNCTION MemoryWriteU8(memory AS U64, offset AS U64, value AS U32) AS I32 |
| uxcapi | MemoryWriteI16 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:275 | FUNCTION MemoryWriteI16(memory AS U64, offset AS U64, value AS I32) AS I32 |
| uxcapi | MemoryWriteU16 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:278 | FUNCTION MemoryWriteU16(memory AS U64, offset AS U64, value AS U32) AS I32 |
| uxcapi | MemoryWriteI32 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:281 | FUNCTION MemoryWriteI32(memory AS U64, offset AS U64, value AS I32) AS I32 |
| uxcapi | MemoryWriteU32 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:284 | FUNCTION MemoryWriteU32(memory AS U64, offset AS U64, value AS U32) AS I32 |
| uxcapi | MemoryWriteI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:287 | FUNCTION MemoryWriteI64(memory AS U64, offset AS U64, value AS I64) AS I32 |
| uxcapi | MemoryWriteU64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:290 | FUNCTION MemoryWriteU64(memory AS U64, offset AS U64, value AS U64) AS I32 |
| uxcapi | MemoryWriteF32 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:293 | FUNCTION MemoryWriteF32(memory AS U64, offset AS U64, value AS F64) AS I32 |
| uxcapi | MemoryWriteF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:296 | FUNCTION MemoryWriteF64(memory AS U64, offset AS U64, value AS F64) AS I32 |
| uxcapi | MemoryWritePtr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:299 | FUNCTION MemoryWritePtr(memory AS U64, offset AS U64, value AS U64) AS I32 |
| uxcapi | MemoryWriteString | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:302 | FUNCTION MemoryWriteString(memory AS U64, offset AS U64, value AS STRING, capacity AS U64) AS I32 |
| uxcapi | MemoryReadI8 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:306 | FUNCTION MemoryReadI8(memory AS U64, offset AS U64) AS I32 |
| uxcapi | MemoryReadU8 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:309 | FUNCTION MemoryReadU8(memory AS U64, offset AS U64) AS U32 |
| uxcapi | MemoryReadI16 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:312 | FUNCTION MemoryReadI16(memory AS U64, offset AS U64) AS I32 |
| uxcapi | MemoryReadU16 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:315 | FUNCTION MemoryReadU16(memory AS U64, offset AS U64) AS U32 |
| uxcapi | MemoryReadI32 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:318 | FUNCTION MemoryReadI32(memory AS U64, offset AS U64) AS I32 |
| uxcapi | MemoryReadU32 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:321 | FUNCTION MemoryReadU32(memory AS U64, offset AS U64) AS U32 |
| uxcapi | MemoryReadI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:324 | FUNCTION MemoryReadI64(memory AS U64, offset AS U64) AS I64 |
| uxcapi | MemoryReadU64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:327 | FUNCTION MemoryReadU64(memory AS U64, offset AS U64) AS U64 |
| uxcapi | MemoryReadF32 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:330 | FUNCTION MemoryReadF32(memory AS U64, offset AS U64) AS F64 |
| uxcapi | MemoryReadF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:333 | FUNCTION MemoryReadF64(memory AS U64, offset AS U64) AS F64 |
| uxcapi | MemoryReadPtr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:336 | FUNCTION MemoryReadPtr(memory AS U64, offset AS U64) AS U64 |
| uxcapi | MemoryReadString | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:339 | FUNCTION MemoryReadString(memory AS U64, offset AS U64) AS STRING |
| uxcapi | CallbackNew | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:343 | FUNCTION CallbackNew(returnKind AS I32, defaultU64 AS U64, defaultF64 AS F64) AS U64 |
| uxcapi | CallbackAddArg | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:346 | FUNCTION CallbackAddArg(callbackHandle AS U64, argumentKind AS I32) AS I32 |
| uxcapi | CallbackBuild | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:349 | FUNCTION CallbackBuild(callbackHandle AS U64) AS I32 |
| uxcapi | CallbackPointer | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:352 | FUNCTION CallbackPointer(callbackHandle AS U64) AS U64 |
| uxcapi | CallbackFree | SUB | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:355 | SUB CallbackFree(callbackHandle AS U64) |
| uxcapi | CallbackPending | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:358 | FUNCTION CallbackPending(callbackHandle AS U64) AS U64 |
| uxcapi | CallbackNext | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:361 | FUNCTION CallbackNext(callbackHandle AS U64) AS U64 |
| uxcapi | EventFree | SUB | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:365 | SUB EventFree(eventHandle AS U64) |
| uxcapi | EventArgCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:368 | FUNCTION EventArgCount(eventHandle AS U64) AS I32 |
| uxcapi | EventArgKind | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:371 | FUNCTION EventArgKind(eventHandle AS U64, index0 AS I32) AS I32 |
| uxcapi | EventArgU64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:374 | FUNCTION EventArgU64(eventHandle AS U64, index0 AS I32) AS U64 |
| uxcapi | EventArgF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:377 | FUNCTION EventArgF64(eventHandle AS U64, index0 AS I32) AS F64 |
| uxcapi | EventArgString | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcapi/uxcapi.bas:380 | FUNCTION EventArgString(eventHandle AS U64, index0 AS I32) AS STRING |
| uxclazz | HashString | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclazz/uxclazz_support.bas:6 | DECLARE FUNCTION HashString(value AS STRING) AS U64 |
| uxclazz | HashCombine | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclazz/uxclazz_support.bas:8 | FUNCTION HashCombine(seed AS U64, value AS U64) AS U64 |
| uxclazz | HashI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclazz/uxclazz_support.bas:12 | FUNCTION HashI64(value AS I64) AS U64 |
| uxclazz | HashString | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclazz/uxclazz_support.bas:16 | FUNCTION HashString(value AS STRING) AS U64 |
| uxclazz | EscapeJson | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclazz/uxclazz_support.bas:26 | FUNCTION EscapeJson(value AS STRING) AS STRING |
| uxclazz | BoolJson | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclazz/uxclazz_support.bas:50 | FUNCTION BoolJson(value AS BOOLEAN) AS STRING |
| uxclz | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:27 | FUNCTION Version() AS U32 |
| uxclz | LastError | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:31 | FUNCTION LastError() AS STRING |
| uxclz | ResetRegistry | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:35 | FUNCTION ResetRegistry() AS I32 |
| uxclz | TypeRegister | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:39 | FUNCTION TypeRegister(name AS STRING, baseType AS U32, flags AS U32) AS U32 |
| uxclz | TypeAddInterface | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:43 | FUNCTION TypeAddInterface(typeId AS U32, interfaceId AS U32) AS I32 |
| uxclz | TypeName | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:47 | FUNCTION TypeName(typeId AS U32) AS STRING |
| uxclz | TypeIsA | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:51 | FUNCTION TypeIsA(typeId AS U32, expectedType AS U32) AS I32 |
| uxclz | TypeHasInterface | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:55 | FUNCTION TypeHasInterface(typeId AS U32, interfaceId AS U32) AS I32 |
| uxclz | TypeMetadataJson | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:59 | FUNCTION TypeMetadataJson(typeId AS U32) AS STRING |
| uxclz | RegistryMetadataJson | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:63 | FUNCTION RegistryMetadataJson() AS STRING |
| uxclz | MethodRegister | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:67 | FUNCTION MethodRegister(typeId AS U32, methodId AS U32, name AS STRING, functionPointer AS U64) AS I32 |
| uxclz | ObjectWrap | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:71 | FUNCTION ObjectWrap(typeId AS U32, payload AS U64, destructorPointer AS U64) AS U64 |
| uxclz | ObjectRetain | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:75 | FUNCTION ObjectRetain(handle AS U64) AS I32 |
| uxclz | ObjectRelease | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:79 | FUNCTION ObjectRelease(handle AS U64) AS I32 |
| uxclz | ObjectIsValid | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:83 | FUNCTION ObjectIsValid(handle AS U64) AS I32 |
| uxclz | ObjectType | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:87 | FUNCTION ObjectType(handle AS U64) AS U32 |
| uxclz | ObjectPayload | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:91 | FUNCTION ObjectPayload(handle AS U64) AS U64 |
| uxclz | ObjectQueryInterface | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:95 | FUNCTION ObjectQueryInterface(handle AS U64, interfaceId AS U32) AS U64 |
| uxclz | ArgsNew | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:99 | FUNCTION ArgsNew() AS U64 |
| uxclz | ArgsFree | SUB | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:103 | SUB ArgsFree(argsHandle AS U64) |
| uxclz | ArgsClear | SUB | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:107 | SUB ArgsClear(argsHandle AS U64) |
| uxclz | ArgsCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:111 | FUNCTION ArgsCount(argsHandle AS U64) AS U32 |
| uxclz | ArgsPushI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:115 | FUNCTION ArgsPushI64(argsHandle AS U64, value AS I64) AS I32 |
| uxclz | ArgsPushU64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:119 | FUNCTION ArgsPushU64(argsHandle AS U64, value AS U64) AS I32 |
| uxclz | ArgsPushF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:123 | FUNCTION ArgsPushF64(argsHandle AS U64, value AS F64) AS I32 |
| uxclz | ArgsPushPtr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:127 | FUNCTION ArgsPushPtr(argsHandle AS U64, value AS U64) AS I32 |
| uxclz | ArgsPushBool | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:131 | FUNCTION ArgsPushBool(argsHandle AS U64, value AS BOOLEAN) AS I32 |
| uxclz | ArgsPushString | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:138 | FUNCTION ArgsPushString(argsHandle AS U64, value AS STRING) AS I32 |
| uxclz | ArgsPushHandle | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:142 | FUNCTION ArgsPushHandle(argsHandle AS U64, value AS U64) AS I32 |
| uxclz | ResultNew | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:146 | FUNCTION ResultNew() AS U64 |
| uxclz | ResultFree | SUB | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:150 | SUB ResultFree(resultHandle AS U64) |
| uxclz | ResultClear | SUB | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:154 | SUB ResultClear(resultHandle AS U64) |
| uxclz | ResultKind | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:158 | FUNCTION ResultKind(resultHandle AS U64) AS U32 |
| uxclz | ResultI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:162 | FUNCTION ResultI64(resultHandle AS U64) AS I64 |
| uxclz | ResultU64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:166 | FUNCTION ResultU64(resultHandle AS U64) AS U64 |
| uxclz | ResultF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:170 | FUNCTION ResultF64(resultHandle AS U64) AS F64 |
| uxclz | ResultPtr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:174 | FUNCTION ResultPtr(resultHandle AS U64) AS U64 |
| uxclz | ResultBool | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:178 | FUNCTION ResultBool(resultHandle AS U64) AS BOOLEAN |
| uxclz | ResultString | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:182 | FUNCTION ResultString(resultHandle AS U64) AS STRING |
| uxclz | ResultHandle | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:186 | FUNCTION ResultHandle(resultHandle AS U64) AS U64 |
| uxclz | InvokeArgs | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:190 | FUNCTION InvokeArgs(objectHandle AS U64, methodId AS U32, argsHandle AS U64, resultHandle AS U64) AS I32 |
| uxclz | MultimethodRegister | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:194 | FUNCTION MultimethodRegister(methodId AS U32, leftType AS U32, rightType AS U32, name AS STRING, functionPointer AS U64) AS I32 |
| uxclz | MultimethodInvokeArgs | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxclz/uxclz.bas:198 | FUNCTION MultimethodInvokeArgs(methodId AS U32, leftHandle AS U64, rightHandle AS U64, argsHandle AS U64, resultHandle AS U64) AS I32 |
| uxcollections | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:8 | FUNCTION Version() AS I32 |
| uxcollections | ListNew | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:13 | FUNCTION ListNew() AS U64 |
| uxcollections | ListFree | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:16 | SUB ListFree(h AS U64) |
| uxcollections | ListCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:19 | FUNCTION ListCount(h AS U64) AS I64 |
| uxcollections | ListClear | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:22 | SUB ListClear(h AS U64) |
| uxcollections | ListPushI64 | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:25 | SUB ListPushI64(h AS U64, x AS I64) |
| uxcollections | ListPushF64 | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:28 | SUB ListPushF64(h AS U64, x AS F64) |
| uxcollections | ListPushStr | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:31 | SUB ListPushStr(h AS U64, s AS STRING) |
| uxcollections | ListRemoveAt | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:34 | FUNCTION ListRemoveAt(h AS U64, idx AS I64) AS I32 |
| uxcollections | ListGetI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:37 | FUNCTION ListGetI64(h AS U64, idx AS I64) AS I64 |
| uxcollections | ListGetF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:40 | FUNCTION ListGetF64(h AS U64, idx AS I64) AS F64 |
| uxcollections | ListGetStr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:43 | FUNCTION ListGetStr(h AS U64, idx AS I64) AS STRING |
| uxcollections | ListSetI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:46 | FUNCTION ListSetI64(h AS U64, idx AS I64, x AS I64) AS I32 |
| uxcollections | ListSetF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:49 | FUNCTION ListSetF64(h AS U64, idx AS I64, x AS F64) AS I32 |
| uxcollections | ListSetStr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:52 | FUNCTION ListSetStr(h AS U64, idx AS I64, s AS STRING) AS I32 |
| uxcollections | ListGetKind | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:56 | FUNCTION ListGetKind(h AS U64, idx AS I64) AS I32 |
| uxcollections | ListSort | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:61 | SUB ListSort(h AS U64) |
| uxcollections | ListSortAlpha | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:64 | SUB ListSortAlpha(h AS U64) |
| uxcollections | ListReverse | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:67 | SUB ListReverse(h AS U64) |
| uxcollections | ListSum | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:72 | FUNCTION ListSum(h AS U64) AS F64 |
| uxcollections | ListAverage | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:75 | FUNCTION ListAverage(h AS U64) AS F64 |
| uxcollections | ListMin | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:78 | FUNCTION ListMin(h AS U64) AS F64 |
| uxcollections | ListMax | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:81 | FUNCTION ListMax(h AS U64) AS F64 |
| uxcollections | ListRange | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:84 | FUNCTION ListRange(h AS U64) AS F64 |
| uxcollections | ListMedian | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:87 | FUNCTION ListMedian(h AS U64) AS F64 |
| uxcollections | ListPercentile | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:90 | FUNCTION ListPercentile(h AS U64, p AS F64) AS F64 |
| uxcollections | ListVariance | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:93 | FUNCTION ListVariance(h AS U64) AS F64 |
| uxcollections | ListStdDev | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:96 | FUNCTION ListStdDev(h AS U64) AS F64 |
| uxcollections | ListStdErr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:99 | FUNCTION ListStdErr(h AS U64) AS F64 |
| uxcollections | ListMode | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:102 | FUNCTION ListMode(h AS U64) AS F64 |
| uxcollections | ListJoin | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:107 | FUNCTION ListJoin(h AS U64, sep AS STRING) AS STRING |
| uxcollections | ListSplitToList | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:110 | FUNCTION ListSplitToList(text AS STRING, sep AS STRING) AS U64 |
| uxcollections | ListToUpper | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:113 | FUNCTION ListToUpper(h AS U64) AS U64 |
| uxcollections | ListToLower | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:116 | FUNCTION ListToLower(h AS U64) AS U64 |
| uxcollections | ListCapitalize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:119 | FUNCTION ListCapitalize(h AS U64) AS U64 |
| uxcollections | ListTrim | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:122 | FUNCTION ListTrim(h AS U64) AS U64 |
| uxcollections | ListFilterByPrefix | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:125 | FUNCTION ListFilterByPrefix(h AS U64, prefix AS STRING) AS U64 |
| uxcollections | ListFilterBySuffix | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:128 | FUNCTION ListFilterBySuffix(h AS U64, suffix AS STRING) AS U64 |
| uxcollections | ListFilterContains | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:131 | FUNCTION ListFilterContains(h AS U64, needle AS STRING) AS U64 |
| uxcollections | ListIndexOfI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:136 | FUNCTION ListIndexOfI64(h AS U64, x AS I64) AS I64 |
| uxcollections | ListIndexOfF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:139 | FUNCTION ListIndexOfF64(h AS U64, x AS F64) AS I64 |
| uxcollections | ListIndexOfStr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:142 | FUNCTION ListIndexOfStr(h AS U64, s AS STRING) AS I64 |
| uxcollections | ListContainsI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:145 | FUNCTION ListContainsI64(h AS U64, x AS I64) AS I32 |
| uxcollections | ListContainsF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:148 | FUNCTION ListContainsF64(h AS U64, x AS F64) AS I32 |
| uxcollections | ListContainsStr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:151 | FUNCTION ListContainsStr(h AS U64, s AS STRING) AS I32 |
| uxcollections | ListCountValueI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:154 | FUNCTION ListCountValueI64(h AS U64, x AS I64) AS I64 |
| uxcollections | ListCountValueF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:157 | FUNCTION ListCountValueF64(h AS U64, x AS F64) AS I64 |
| uxcollections | ListCountValueStr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:160 | FUNCTION ListCountValueStr(h AS U64, s AS STRING) AS I64 |
| uxcollections | ListSlice | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:163 | FUNCTION ListSlice(h AS U64, startIdx AS I64, endIdx AS I64) AS U64 |
| uxcollections | ListExtend | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:166 | SUB ListExtend(dstH AS U64, srcH AS U64) |
| uxcollections | ListInsertAtI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:169 | FUNCTION ListInsertAtI64(h AS U64, idx AS I64, x AS I64) AS I32 |
| uxcollections | ListInsertAtF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:172 | FUNCTION ListInsertAtF64(h AS U64, idx AS I64, x AS F64) AS I32 |
| uxcollections | ListInsertAtStr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:175 | FUNCTION ListInsertAtStr(h AS U64, idx AS I64, s AS STRING) AS I32 |
| uxcollections | ListUnique | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:178 | FUNCTION ListUnique(h AS U64) AS U64 |
| uxcollections | ListClone | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:181 | FUNCTION ListClone(h AS U64) AS U64 |
| uxcollections | StackNew | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:186 | FUNCTION StackNew() AS U64 |
| uxcollections | StackFree | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:189 | SUB StackFree(h AS U64) |
| uxcollections | StackCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:192 | FUNCTION StackCount(h AS U64) AS I64 |
| uxcollections | StackPushI64 | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:195 | SUB StackPushI64(h AS U64, x AS I64) |
| uxcollections | StackPushF64 | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:198 | SUB StackPushF64(h AS U64, x AS F64) |
| uxcollections | StackPushStr | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:201 | SUB StackPushStr(h AS U64, s AS STRING) |
| uxcollections | StackPopI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:204 | FUNCTION StackPopI64(h AS U64) AS I64 |
| uxcollections | StackPopF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:207 | FUNCTION StackPopF64(h AS U64) AS F64 |
| uxcollections | StackPopStr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:210 | FUNCTION StackPopStr(h AS U64) AS STRING |
| uxcollections | StackPeekKind | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:213 | FUNCTION StackPeekKind(h AS U64) AS I32 |
| uxcollections | StackPeekI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:216 | FUNCTION StackPeekI64(h AS U64) AS I64 |
| uxcollections | StackPeekF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:219 | FUNCTION StackPeekF64(h AS U64) AS F64 |
| uxcollections | StackPeekStr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:222 | FUNCTION StackPeekStr(h AS U64) AS STRING |
| uxcollections | StackIsEmpty | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:225 | FUNCTION StackIsEmpty(h AS U64) AS I32 |
| uxcollections | StackClear | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:228 | SUB StackClear(h AS U64) |
| uxcollections | StackClone | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:231 | FUNCTION StackClone(h AS U64) AS U64 |
| uxcollections | StackContainsI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:234 | FUNCTION StackContainsI64(h AS U64, x AS I64) AS I32 |
| uxcollections | StackContainsF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:237 | FUNCTION StackContainsF64(h AS U64, x AS F64) AS I32 |
| uxcollections | StackContainsStr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:240 | FUNCTION StackContainsStr(h AS U64, s AS STRING) AS I32 |
| uxcollections | StackToList | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:243 | FUNCTION StackToList(h AS U64) AS U64 |
| uxcollections | StackPushRange | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:246 | SUB StackPushRange(h AS U64, listH AS U64) |
| uxcollections | QueueNew | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:251 | FUNCTION QueueNew() AS U64 |
| uxcollections | QueueFree | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:254 | SUB QueueFree(h AS U64) |
| uxcollections | QueueCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:257 | FUNCTION QueueCount(h AS U64) AS I64 |
| uxcollections | QueuePushI64 | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:260 | SUB QueuePushI64(h AS U64, x AS I64) |
| uxcollections | QueuePushF64 | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:263 | SUB QueuePushF64(h AS U64, x AS F64) |
| uxcollections | QueuePushStr | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:266 | SUB QueuePushStr(h AS U64, s AS STRING) |
| uxcollections | QueuePopI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:269 | FUNCTION QueuePopI64(h AS U64) AS I64 |
| uxcollections | QueuePopF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:272 | FUNCTION QueuePopF64(h AS U64) AS F64 |
| uxcollections | QueuePopStr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:275 | FUNCTION QueuePopStr(h AS U64) AS STRING |
| uxcollections | QueuePeekKind | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:278 | FUNCTION QueuePeekKind(h AS U64) AS I32 |
| uxcollections | QueuePeekI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:281 | FUNCTION QueuePeekI64(h AS U64) AS I64 |
| uxcollections | QueuePeekF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:284 | FUNCTION QueuePeekF64(h AS U64) AS F64 |
| uxcollections | QueuePeekStr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:287 | FUNCTION QueuePeekStr(h AS U64) AS STRING |
| uxcollections | QueueIsEmpty | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:290 | FUNCTION QueueIsEmpty(h AS U64) AS I32 |
| uxcollections | QueueClear | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:293 | SUB QueueClear(h AS U64) |
| uxcollections | QueueClone | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:296 | FUNCTION QueueClone(h AS U64) AS U64 |
| uxcollections | QueueContainsI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:299 | FUNCTION QueueContainsI64(h AS U64, x AS I64) AS I32 |
| uxcollections | QueueContainsF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:302 | FUNCTION QueueContainsF64(h AS U64, x AS F64) AS I32 |
| uxcollections | QueueContainsStr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:305 | FUNCTION QueueContainsStr(h AS U64, s AS STRING) AS I32 |
| uxcollections | QueueToList | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:308 | FUNCTION QueueToList(h AS U64) AS U64 |
| uxcollections | QueuePushRange | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:311 | SUB QueuePushRange(h AS U64, listH AS U64) |
| uxcollections | DequeNew | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:316 | FUNCTION DequeNew() AS U64 |
| uxcollections | DequeFree | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:319 | SUB DequeFree(h AS U64) |
| uxcollections | DequeCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:322 | FUNCTION DequeCount(h AS U64) AS I64 |
| uxcollections | DequePushFrontI64 | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:325 | SUB DequePushFrontI64(h AS U64, x AS I64) |
| uxcollections | DequePushBackI64 | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:328 | SUB DequePushBackI64(h AS U64, x AS I64) |
| uxcollections | DequePushFrontF64 | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:331 | SUB DequePushFrontF64(h AS U64, x AS F64) |
| uxcollections | DequePushBackF64 | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:334 | SUB DequePushBackF64(h AS U64, x AS F64) |
| uxcollections | DequePushFrontStr | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:337 | SUB DequePushFrontStr(h AS U64, s AS STRING) |
| uxcollections | DequePushBackStr | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:340 | SUB DequePushBackStr(h AS U64, s AS STRING) |
| uxcollections | DequePopFrontI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:343 | FUNCTION DequePopFrontI64(h AS U64) AS I64 |
| uxcollections | DequePopBackI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:346 | FUNCTION DequePopBackI64(h AS U64) AS I64 |
| uxcollections | DequePopFrontF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:349 | FUNCTION DequePopFrontF64(h AS U64) AS F64 |
| uxcollections | DequePopBackF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:352 | FUNCTION DequePopBackF64(h AS U64) AS F64 |
| uxcollections | DequePopFrontStr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:355 | FUNCTION DequePopFrontStr(h AS U64) AS STRING |
| uxcollections | DequePopBackStr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:358 | FUNCTION DequePopBackStr(h AS U64) AS STRING |
| uxcollections | DequePeekFrontKind | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:361 | FUNCTION DequePeekFrontKind(h AS U64) AS I32 |
| uxcollections | DequePeekBackKind | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:364 | FUNCTION DequePeekBackKind(h AS U64) AS I32 |
| uxcollections | DequePeekFrontI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:367 | FUNCTION DequePeekFrontI64(h AS U64) AS I64 |
| uxcollections | DequePeekFrontF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:370 | FUNCTION DequePeekFrontF64(h AS U64) AS F64 |
| uxcollections | DequePeekFrontStr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:373 | FUNCTION DequePeekFrontStr(h AS U64) AS STRING |
| uxcollections | DequePeekBackI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:376 | FUNCTION DequePeekBackI64(h AS U64) AS I64 |
| uxcollections | DequePeekBackF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:379 | FUNCTION DequePeekBackF64(h AS U64) AS F64 |
| uxcollections | DequePeekBackStr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:382 | FUNCTION DequePeekBackStr(h AS U64) AS STRING |
| uxcollections | DequeIsEmpty | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:385 | FUNCTION DequeIsEmpty(h AS U64) AS I32 |
| uxcollections | DequeClear | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:388 | SUB DequeClear(h AS U64) |
| uxcollections | DequeClone | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:391 | FUNCTION DequeClone(h AS U64) AS U64 |
| uxcollections | DequeContainsI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:394 | FUNCTION DequeContainsI64(h AS U64, x AS I64) AS I32 |
| uxcollections | DequeContainsF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:397 | FUNCTION DequeContainsF64(h AS U64, x AS F64) AS I32 |
| uxcollections | DequeContainsStr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:400 | FUNCTION DequeContainsStr(h AS U64, s AS STRING) AS I32 |
| uxcollections | DequeToList | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:403 | FUNCTION DequeToList(h AS U64) AS U64 |
| uxcollections | DequePushRangeFront | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:406 | SUB DequePushRangeFront(h AS U64, listH AS U64) |
| uxcollections | DequePushRangeBack | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:409 | SUB DequePushRangeBack(h AS U64, listH AS U64) |
| uxcollections | DequeRotate | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:412 | SUB DequeRotate(h AS U64, n AS I64) |
| uxcollections | DictNew | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:417 | FUNCTION DictNew() AS U64 |
| uxcollections | DictFree | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:420 | SUB DictFree(h AS U64) |
| uxcollections | DictCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:423 | FUNCTION DictCount(h AS U64) AS I64 |
| uxcollections | DictSetI64 | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:426 | SUB DictSetI64(h AS U64, key AS STRING, x AS I64) |
| uxcollections | DictSetF64 | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:429 | SUB DictSetF64(h AS U64, key AS STRING, x AS F64) |
| uxcollections | DictSetStr | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:432 | SUB DictSetStr(h AS U64, key AS STRING, s AS STRING) |
| uxcollections | DictHas | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:435 | FUNCTION DictHas(h AS U64, key AS STRING) AS I32 |
| uxcollections | DictRemove | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:438 | FUNCTION DictRemove(h AS U64, key AS STRING) AS I32 |
| uxcollections | DictGetI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:441 | FUNCTION DictGetI64(h AS U64, key AS STRING) AS I64 |
| uxcollections | DictGetF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:444 | FUNCTION DictGetF64(h AS U64, key AS STRING) AS F64 |
| uxcollections | DictGetStr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:447 | FUNCTION DictGetStr(h AS U64, key AS STRING) AS STRING |
| uxcollections | DictGetKind | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:450 | FUNCTION DictGetKind(h AS U64, key AS STRING) AS I32 |
| uxcollections | DictKeyAt | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:454 | FUNCTION DictKeyAt(h AS U64, idx AS I64) AS STRING |
| uxcollections | DictKeysAsList | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:457 | FUNCTION DictKeysAsList(h AS U64) AS U64 |
| uxcollections | DictValuesAsList | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:460 | FUNCTION DictValuesAsList(h AS U64) AS U64 |
| uxcollections | DictGetOrDefaultI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:463 | FUNCTION DictGetOrDefaultI64(h AS U64, key AS STRING, defVal AS I64) AS I64 |
| uxcollections | DictGetOrDefaultF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:466 | FUNCTION DictGetOrDefaultF64(h AS U64, key AS STRING, defVal AS F64) AS F64 |
| uxcollections | DictGetOrDefaultStr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:469 | FUNCTION DictGetOrDefaultStr(h AS U64, key AS STRING, defVal AS STRING) AS STRING |
| uxcollections | DictSetDefaultI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:472 | FUNCTION DictSetDefaultI64(h AS U64, key AS STRING, defVal AS I64) AS I64 |
| uxcollections | DictSetDefaultF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:475 | FUNCTION DictSetDefaultF64(h AS U64, key AS STRING, defVal AS F64) AS F64 |
| uxcollections | DictSetDefaultStr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:478 | FUNCTION DictSetDefaultStr(h AS U64, key AS STRING, defVal AS STRING) AS STRING |
| uxcollections | DictPopI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:481 | FUNCTION DictPopI64(h AS U64, key AS STRING) AS I64 |
| uxcollections | DictPopF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:484 | FUNCTION DictPopF64(h AS U64, key AS STRING) AS F64 |
| uxcollections | DictPopStr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:487 | FUNCTION DictPopStr(h AS U64, key AS STRING) AS STRING |
| uxcollections | DictFirstKey | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:490 | FUNCTION DictFirstKey(h AS U64) AS STRING |
| uxcollections | DictLastKey | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:493 | FUNCTION DictLastKey(h AS U64) AS STRING |
| uxcollections | DictPopFirst | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:496 | FUNCTION DictPopFirst(h AS U64) AS I32 |
| uxcollections | DictPopLast | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:499 | FUNCTION DictPopLast(h AS U64) AS I32 |
| uxcollections | DictIsEmpty | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:502 | FUNCTION DictIsEmpty(h AS U64) AS I32 |
| uxcollections | DictContainsValueI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:505 | FUNCTION DictContainsValueI64(h AS U64, x AS I64) AS I32 |
| uxcollections | DictContainsValueF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:508 | FUNCTION DictContainsValueF64(h AS U64, x AS F64) AS I32 |
| uxcollections | DictContainsValueStr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:511 | FUNCTION DictContainsValueStr(h AS U64, s AS STRING) AS I32 |
| uxcollections | DictClone | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:514 | FUNCTION DictClone(h AS U64) AS U64 |
| uxcollections | DictUpdate | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:517 | SUB DictUpdate(dstH AS U64, srcH AS U64) |
| uxcollections | DictMerge | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:520 | FUNCTION DictMerge(aH AS U64, bH AS U64) AS U64 |
| uxcollections | DictInvert | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:523 | FUNCTION DictInvert(h AS U64) AS U64 |
| uxcollections | DictEquals | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:526 | FUNCTION DictEquals(aH AS U64, bH AS U64) AS I32 |
| uxcollections | SetNew | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:531 | FUNCTION SetNew() AS U64 |
| uxcollections | SetFree | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:534 | SUB SetFree(h AS U64) |
| uxcollections | SetCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:537 | FUNCTION SetCount(h AS U64) AS I64 |
| uxcollections | SetAdd | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:540 | SUB SetAdd(h AS U64, key AS STRING) |
| uxcollections | SetContains | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:543 | FUNCTION SetContains(h AS U64, key AS STRING) AS I32 |
| uxcollections | SetRemove | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:546 | FUNCTION SetRemove(h AS U64, key AS STRING) AS I32 |
| uxcollections | SetKeyAt | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:549 | FUNCTION SetKeyAt(h AS U64, idx AS I64) AS STRING |
| uxcollections | SetUnion | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:552 | FUNCTION SetUnion(aH AS U64, bH AS U64) AS U64 |
| uxcollections | SetIntersect | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:555 | FUNCTION SetIntersect(aH AS U64, bH AS U64) AS U64 |
| uxcollections | SetDifference | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:558 | FUNCTION SetDifference(aH AS U64, bH AS U64) AS U64 |
| uxcollections | SetSymmetricDifference | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:561 | FUNCTION SetSymmetricDifference(aH AS U64, bH AS U64) AS U64 |
| uxcollections | SetIsSupersetOf | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:564 | FUNCTION SetIsSupersetOf(aH AS U64, bH AS U64) AS I32 |
| uxcollections | SetIsSubsetOf | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:567 | FUNCTION SetIsSubsetOf(aH AS U64, bH AS U64) AS I32 |
| uxcollections | SetIsDisjoint | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:570 | FUNCTION SetIsDisjoint(aH AS U64, bH AS U64) AS I32 |
| uxcollections | SetEquals | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:573 | FUNCTION SetEquals(aH AS U64, bH AS U64) AS I32 |
| uxcollections | SetIsEmpty | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:576 | FUNCTION SetIsEmpty(h AS U64) AS I32 |
| uxcollections | SetToList | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:579 | FUNCTION SetToList(h AS U64) AS U64 |
| uxcollections | SetClone | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:582 | FUNCTION SetClone(h AS U64) AS U64 |
| uxcollections | SetAddRange | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:585 | SUB SetAddRange(h AS U64, listH AS U64) |
| uxcollections | SetRemoveRange | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:588 | SUB SetRemoveRange(h AS U64, listH AS U64) |
| uxcollections | SetPop | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:591 | FUNCTION SetPop(h AS U64) AS STRING |
| uxcollections | TreeNew | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:596 | FUNCTION TreeNew() AS U64 |
| uxcollections | TreeFree | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:599 | SUB TreeFree(h AS U64) |
| uxcollections | TreeCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:602 | FUNCTION TreeCount(h AS U64) AS I64 |
| uxcollections | TreeHeight | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:605 | FUNCTION TreeHeight(h AS U64) AS I64 |
| uxcollections | TreeSetI64 | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:608 | SUB TreeSetI64(h AS U64, key AS STRING, x AS I64) |
| uxcollections | TreeSetF64 | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:611 | SUB TreeSetF64(h AS U64, key AS STRING, x AS F64) |
| uxcollections | TreeSetStr | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:614 | SUB TreeSetStr(h AS U64, key AS STRING, s AS STRING) |
| uxcollections | TreeHas | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:617 | FUNCTION TreeHas(h AS U64, key AS STRING) AS I32 |
| uxcollections | TreeGetI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:620 | FUNCTION TreeGetI64(h AS U64, key AS STRING) AS I64 |
| uxcollections | TreeGetF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:623 | FUNCTION TreeGetF64(h AS U64, key AS STRING) AS F64 |
| uxcollections | TreeGetStr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:626 | FUNCTION TreeGetStr(h AS U64, key AS STRING) AS STRING |
| uxcollections | TreeGetKind | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:629 | FUNCTION TreeGetKind(h AS U64, key AS STRING) AS I32 |
| uxcollections | TreeRemove | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:632 | FUNCTION TreeRemove(h AS U64, key AS STRING) AS I32 |
| uxcollections | NodeNewStr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:637 | FUNCTION NodeNewStr(s AS STRING) AS U64 |
| uxcollections | NodeFree | SUB | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:640 | SUB NodeFree(h AS U64) |
| uxcollections | NodeAppendChildStr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:643 | FUNCTION NodeAppendChildStr(h AS U64, s AS STRING) AS U64 |
| uxcollections | NodeChildCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:646 | FUNCTION NodeChildCount(h AS U64) AS I64 |
| uxcollections | NodeDepth | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:649 | FUNCTION NodeDepth(h AS U64) AS I64 |
| uxcollections | NodeMaxHeight | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:652 | FUNCTION NodeMaxHeight(h AS U64) AS I64 |
| uxcollections | NodeGetStr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:655 | FUNCTION NodeGetStr(h AS U64) AS STRING |
| uxcollections | GraphBackendAvailable | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:660 | FUNCTION GraphBackendAvailable() AS I32 |
| uxcollections | DataframeBackendAvailable | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcollections/uxcollections.bas:663 | FUNCTION DataframeBackendAvailable() AS I32 |
| uxcompress | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcompress/uxcompress.bas:3 | FUNCTION Version() AS STRING |
| uxcompress | Compress | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcompress/uxcompress.bas:7 | FUNCTION Compress(sourcePtr AS U64, sourceSize AS U64, level AS I32) AS U64 |
| uxcompress | CompressText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcompress/uxcompress.bas:11 | FUNCTION CompressText(sourceText AS STRING, level AS I32) AS U64 |
| uxcompress | Decompress | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcompress/uxcompress.bas:15 | FUNCTION Decompress(sourcePtr AS U64, sourceSize AS U64, expectedSize AS U64) AS U64 |
| uxcompress | BlobData | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcompress/uxcompress.bas:19 | FUNCTION BlobData(blob AS U64) AS U64 |
| uxcompress | BlobSize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcompress/uxcompress.bas:23 | FUNCTION BlobSize(blob AS U64) AS U64 |
| uxcompress | BlobFree | SUB | H | H | H | H | H | H | H | U | libsx/uxcompress/uxcompress.bas:27 | SUB BlobFree(blob AS U64) |
| uxcompress | CompressFile | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcompress/uxcompress.bas:31 | FUNCTION CompressFile(sourcePath AS STRING, targetPath AS STRING, level AS I32) AS I32 |
| uxcompress | DecompressFile | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcompress/uxcompress.bas:35 | FUNCTION DecompressFile(sourcePath AS STRING, targetPath AS STRING) AS I32 |
| uxcompress | ErrorText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcompress/uxcompress.bas:39 | FUNCTION ErrorText() AS STRING |
| uxcompress | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcompress/uxcompress_easy.bas:3 | FUNCTION Version() AS STRING |
| uxcompress | Compress | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcompress/uxcompress_easy.bas:7 | FUNCTION Compress(sourcePtr AS U64, sourceSize AS U64, level AS I32) AS U64 |
| uxcompress | CompressText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcompress/uxcompress_easy.bas:11 | FUNCTION CompressText(sourceText AS STRING, level AS I32) AS U64 |
| uxcompress | Decompress | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcompress/uxcompress_easy.bas:15 | FUNCTION Decompress(sourcePtr AS U64, sourceSize AS U64, expectedSize AS U64) AS U64 |
| uxcompress | BlobData | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcompress/uxcompress_easy.bas:19 | FUNCTION BlobData(blob AS U64) AS U64 |
| uxcompress | BlobSize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcompress/uxcompress_easy.bas:23 | FUNCTION BlobSize(blob AS U64) AS U64 |
| uxcompress | BlobFree | SUB | H | H | H | H | H | H | H | U | libsx/uxcompress/uxcompress_easy.bas:27 | SUB BlobFree(blob AS U64) |
| uxcompress | CompressFile | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcompress/uxcompress_easy.bas:31 | FUNCTION CompressFile(sourcePath AS STRING, targetPath AS STRING, level AS I32) AS I32 |
| uxcompress | DecompressFile | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcompress/uxcompress_easy.bas:35 | FUNCTION DecompressFile(sourcePath AS STRING, targetPath AS STRING) AS I32 |
| uxcompress | ErrorText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcompress/uxcompress_easy.bas:39 | FUNCTION ErrorText() AS STRING |
| uxconfig | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxconfig/uxconfig.bas:6 | FUNCTION Version() AS STRING |
| uxconfig | Open | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxconfig/uxconfig.bas:10 | FUNCTION Open(path AS STRING) AS U64 |
| uxconfig | Close | SUB | H | H | H | H | H | H | H | U | libsx/uxconfig/uxconfig.bas:14 | SUB Close(handle AS U64) |
| uxconfig | GetString | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxconfig/uxconfig.bas:18 | FUNCTION GetString(handle AS U64,section AS STRING,key AS STRING,defaultValue AS STRING) AS STRING |
| uxconfig | GetI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxconfig/uxconfig.bas:22 | FUNCTION GetI64(handle AS U64,section AS STRING,key AS STRING,defaultValue AS I64) AS I64 |
| uxconfig | GetF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxconfig/uxconfig.bas:26 | FUNCTION GetF64(handle AS U64,section AS STRING,key AS STRING,defaultValue AS F64) AS F64 |
| uxconfig | GetBoolean | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxconfig/uxconfig.bas:30 | FUNCTION GetBoolean(handle AS U64,section AS STRING,key AS STRING,defaultValue AS I32) AS I32 |
| uxconfig | SetString | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxconfig/uxconfig.bas:34 | FUNCTION SetString(handle AS U64,section AS STRING,key AS STRING,value AS STRING) AS I32 |
| uxconfig | SetI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxconfig/uxconfig.bas:38 | FUNCTION SetI64(handle AS U64,section AS STRING,key AS STRING,value AS I64) AS I32 |
| uxconfig | SetF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxconfig/uxconfig.bas:42 | FUNCTION SetF64(handle AS U64,section AS STRING,key AS STRING,value AS F64) AS I32 |
| uxconfig | SetBoolean | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxconfig/uxconfig.bas:46 | FUNCTION SetBoolean(handle AS U64,section AS STRING,key AS STRING,value AS I32) AS I32 |
| uxconfig | DeleteKey | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxconfig/uxconfig.bas:50 | FUNCTION DeleteKey(handle AS U64,section AS STRING,key AS STRING) AS I32 |
| uxconfig | DeleteSection | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxconfig/uxconfig.bas:54 | FUNCTION DeleteSection(handle AS U64,section AS STRING) AS I32 |
| uxconfig | HasKey | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxconfig/uxconfig.bas:58 | FUNCTION HasKey(handle AS U64,section AS STRING,key AS STRING) AS I32 |
| uxconfig | Path | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxconfig/uxconfig.bas:62 | FUNCTION Path(handle AS U64) AS STRING |
| uxconfig | ErrorText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxconfig/uxconfig.bas:66 | FUNCTION ErrorText() AS STRING |
| uxcrypto | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcrypto/uxcrypto.bas:3 | FUNCTION Version() AS STRING |
| uxcrypto | Initialize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcrypto/uxcrypto.bas:7 | FUNCTION Initialize() AS I32 |
| uxcrypto | RandomBlob | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcrypto/uxcrypto.bas:11 | FUNCTION RandomBlob(size AS U64) AS U64 |
| uxcrypto | BlobData | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcrypto/uxcrypto.bas:15 | FUNCTION BlobData(blob AS U64) AS U64 |
| uxcrypto | BlobSize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcrypto/uxcrypto.bas:19 | FUNCTION BlobSize(blob AS U64) AS U64 |
| uxcrypto | BlobFree | SUB | H | H | H | H | H | H | H | U | libsx/uxcrypto/uxcrypto.bas:23 | SUB BlobFree(blob AS U64) |
| uxcrypto | Sha256Hex | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcrypto/uxcrypto.bas:27 | FUNCTION Sha256Hex(dataPtr AS U64, size AS U64) AS STRING |
| uxcrypto | Sha256Text | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcrypto/uxcrypto.bas:31 | FUNCTION Sha256Text(text AS STRING) AS STRING |
| uxcrypto | PasswordHash | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcrypto/uxcrypto.bas:35 | FUNCTION PasswordHash(password AS STRING) AS STRING |
| uxcrypto | PasswordVerify | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcrypto/uxcrypto.bas:39 | FUNCTION PasswordVerify(encodedHash AS STRING, password AS STRING) AS I32 |
| uxcrypto | SecretboxEncrypt | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcrypto/uxcrypto.bas:43 | FUNCTION SecretboxEncrypt(messagePtr AS U64, messageSize AS U64, keyPtr AS U64, keySize AS U64) AS U64 |
| uxcrypto | SecretboxDecrypt | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcrypto/uxcrypto.bas:47 | FUNCTION SecretboxDecrypt(encryptedPtr AS U64, encryptedSize AS U64, keyPtr AS U64, keySize AS U64) AS U64 |
| uxcrypto | ErrorText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcrypto/uxcrypto.bas:51 | FUNCTION ErrorText() AS STRING |
| uxcrypto | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcrypto/uxcrypto_easy.bas:3 | FUNCTION Version() AS STRING |
| uxcrypto | Initialize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcrypto/uxcrypto_easy.bas:7 | FUNCTION Initialize() AS I32 |
| uxcrypto | RandomBlob | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcrypto/uxcrypto_easy.bas:11 | FUNCTION RandomBlob(size AS U64) AS U64 |
| uxcrypto | BlobData | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcrypto/uxcrypto_easy.bas:15 | FUNCTION BlobData(blob AS U64) AS U64 |
| uxcrypto | BlobSize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcrypto/uxcrypto_easy.bas:19 | FUNCTION BlobSize(blob AS U64) AS U64 |
| uxcrypto | BlobFree | SUB | H | H | H | H | H | H | H | U | libsx/uxcrypto/uxcrypto_easy.bas:23 | SUB BlobFree(blob AS U64) |
| uxcrypto | Sha256Hex | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcrypto/uxcrypto_easy.bas:27 | FUNCTION Sha256Hex(dataPtr AS U64, size AS U64) AS STRING |
| uxcrypto | Sha256Text | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcrypto/uxcrypto_easy.bas:31 | FUNCTION Sha256Text(text AS STRING) AS STRING |
| uxcrypto | PasswordHash | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcrypto/uxcrypto_easy.bas:35 | FUNCTION PasswordHash(password AS STRING) AS STRING |
| uxcrypto | PasswordVerify | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcrypto/uxcrypto_easy.bas:39 | FUNCTION PasswordVerify(encodedHash AS STRING, password AS STRING) AS I32 |
| uxcrypto | SecretboxEncrypt | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcrypto/uxcrypto_easy.bas:43 | FUNCTION SecretboxEncrypt(messagePtr AS U64, messageSize AS U64, keyPtr AS U64, keySize AS U64) AS U64 |
| uxcrypto | SecretboxDecrypt | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcrypto/uxcrypto_easy.bas:47 | FUNCTION SecretboxDecrypt(encryptedPtr AS U64, encryptedSize AS U64, keyPtr AS U64, keySize AS U64) AS U64 |
| uxcrypto | ErrorText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxcrypto/uxcrypto_easy.bas:51 | FUNCTION ErrorText() AS STRING |
| uxdataframe | RuntimeVersion | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataframe/uxdataframe.bas:8 | FUNCTION RuntimeVersion() AS I32 |
| uxdataframe | DuckDBAvailable | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataframe/uxdataframe.bas:12 | FUNCTION DuckDBAvailable() AS I32 |
| uxdataframe | DuckDBVersion | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataframe/uxdataframe.bas:16 | FUNCTION DuckDBVersion() AS STRING |
| uxdataframe | LastError | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataframe/uxdataframe.bas:20 | FUNCTION LastError(df AS U64) AS STRING |
| uxdataframe | OpenMemory | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataframe/uxdataframe.bas:24 | FUNCTION OpenMemory() AS U64 |
| uxdataframe | OpenDatabase | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataframe/uxdataframe.bas:28 | FUNCTION OpenDatabase(path AS STRING) AS U64 |
| uxdataframe | Free | SUB | H | H | H | H | H | H | H | U | libsx/uxdataframe/uxdataframe.bas:32 | SUB Free(df AS U64) |
| uxdataframe | LoadCSV | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataframe/uxdataframe.bas:36 | FUNCTION LoadCSV(path AS STRING, header AS I32) AS U64 |
| uxdataframe | LoadParquet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataframe/uxdataframe.bas:40 | FUNCTION LoadParquet(path AS STRING) AS U64 |
| uxdataframe | Exec | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataframe/uxdataframe.bas:44 | FUNCTION Exec(df AS U64, sql AS STRING) AS I32 |
| uxdataframe | Query | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataframe/uxdataframe.bas:48 | FUNCTION Query(df AS U64, sql AS STRING) AS U64 |
| uxdataframe | RowCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataframe/uxdataframe.bas:52 | FUNCTION RowCount(df AS U64) AS I64 |
| uxdataframe | ColCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataframe/uxdataframe.bas:56 | FUNCTION ColCount(df AS U64) AS I32 |
| uxdataframe | ColName | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataframe/uxdataframe.bas:60 | FUNCTION ColName(df AS U64, col AS I32) AS STRING |
| uxdataframe | GetF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataframe/uxdataframe.bas:64 | FUNCTION GetF64(df AS U64, row AS I64, col AS I32) AS F64 |
| uxdataframe | GetText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataframe/uxdataframe.bas:68 | FUNCTION GetText(df AS U64, row AS I64, col AS I32) AS STRING |
| uxdataframe | Head | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataframe/uxdataframe.bas:72 | FUNCTION Head(df AS U64, n AS I64) AS U64 |
| uxdataframe | SelectCols | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataframe/uxdataframe.bas:76 | FUNCTION SelectCols(df AS U64, columns AS STRING) AS U64 |
| uxdataframe | Filter | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataframe/uxdataframe.bas:80 | FUNCTION Filter(df AS U64, whereSql AS STRING) AS U64 |
| uxdataframe | OrderBy | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataframe/uxdataframe.bas:84 | FUNCTION OrderBy(df AS U64, orderSql AS STRING) AS U64 |
| uxdataframe | Describe | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataframe/uxdataframe.bas:88 | FUNCTION Describe(df AS U64) AS U64 |
| uxdataframe | GroupMean | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataframe/uxdataframe.bas:92 | FUNCTION GroupMean(df AS U64, groupCol AS STRING, valueCol AS STRING) AS U64 |
| uxdataframe | JoinInner | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataframe/uxdataframe.bas:96 | FUNCTION JoinInner(leftDf AS U64, rightDf AS U64, leftKey AS STRING, rightKey AS STRING) AS U64 |
| uxdataframe | ToCSV | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataframe/uxdataframe.bas:100 | FUNCTION ToCSV(df AS U64, path AS STRING) AS I32 |
| uxdataframe | ToParquet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataframe/uxdataframe.bas:104 | FUNCTION ToParquet(df AS U64, path AS STRING) AS I32 |
| uxdataframe | ToF64Matrix | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataframe/uxdataframe.bas:108 | FUNCTION ToF64Matrix(df AS U64) AS U64 |
| uxdataframe | MatrixFree | SUB | H | H | H | H | H | H | H | U | libsx/uxdataframe/uxdataframe.bas:112 | SUB MatrixFree(m AS U64) |
| uxdataframe | MatrixRows | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataframe/uxdataframe.bas:116 | FUNCTION MatrixRows(m AS U64) AS I64 |
| uxdataframe | MatrixCols | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataframe/uxdataframe.bas:120 | FUNCTION MatrixCols(m AS U64) AS I32 |
| uxdataframe | MatrixDataPtr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataframe/uxdataframe.bas:124 | FUNCTION MatrixDataPtr(m AS U64) AS U64 |
| uxdataframe | MatrixGet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataframe/uxdataframe.bas:128 | FUNCTION MatrixGet(m AS U64, row AS I64, col AS I32) AS F64 |
| uxdataset | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:20 | FUNCTION Version() AS I32 |
| uxdataset | Backend | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:24 | FUNCTION Backend() AS STRING |
| uxdataset | Create | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:28 | FUNCTION Create(rows AS I32, inputDim AS I32, targetDim AS I32) AS U64 |
| uxdataset | Free | SUB | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:32 | SUB Free(ds AS U64) |
| uxdataset | Clone | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:36 | FUNCTION Clone(ds AS U64) AS U64 |
| uxdataset | LoadCSV | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:40 | FUNCTION LoadCSV(path AS STRING, inputDim AS I32, targetDim AS I32, hasHeader AS I32) AS U64 |
| uxdataset | SaveCSV | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:44 | FUNCTION SaveCSV(ds AS U64, path AS STRING) AS I32 |
| uxdataset | RowCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:48 | FUNCTION RowCount(ds AS U64) AS I32 |
| uxdataset | InputDim | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:52 | FUNCTION InputDim(ds AS U64) AS I32 |
| uxdataset | TargetDim | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:56 | FUNCTION TargetDim(ds AS U64) AS I32 |
| uxdataset | XPtr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:60 | FUNCTION XPtr(ds AS U64) AS U64 |
| uxdataset | YPtr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:64 | FUNCTION YPtr(ds AS U64) AS U64 |
| uxdataset | GetX | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:68 | FUNCTION GetX(ds AS U64, row AS I32, col AS I32) AS F64 |
| uxdataset | SetX | SUB | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:72 | SUB SetX(ds AS U64, row AS I32, col AS I32, value AS F64) |
| uxdataset | GetY | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:76 | FUNCTION GetY(ds AS U64, row AS I32, col AS I32) AS F64 |
| uxdataset | SetY | SUB | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:80 | SUB SetY(ds AS U64, row AS I32, col AS I32, value AS F64) |
| uxdataset | Shuffle | SUB | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:84 | SUB Shuffle(ds AS U64, seed AS U64) |
| uxdataset | SplitTrain | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:88 | FUNCTION SplitTrain(ds AS U64, trainRatio AS F64, seed AS U64) AS U64 |
| uxdataset | SplitTest | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:92 | FUNCTION SplitTest(ds AS U64, trainRatio AS F64, seed AS U64) AS U64 |
| uxdataset | ScalerFitStandard | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:96 | FUNCTION ScalerFitStandard(ds AS U64) AS U64 |
| uxdataset | ScalerFitMinMax | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:100 | FUNCTION ScalerFitMinMax(ds AS U64) AS U64 |
| uxdataset | ScalerFree | SUB | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:104 | SUB ScalerFree(sc AS U64) |
| uxdataset | ScalerTransform | SUB | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:108 | SUB ScalerTransform(sc AS U64, ds AS U64) |
| uxdataset | ScalerInverseTransform | SUB | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:112 | SUB ScalerInverseTransform(sc AS U64, ds AS U64) |
| uxdataset | FillMissingMean | SUB | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:116 | SUB FillMissingMean(ds AS U64) |
| uxdataset | BatchCreate | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:120 | FUNCTION BatchCreate(ds AS U64, batchSize AS I32, shuffle AS I32, seed AS U64) AS U64 |
| uxdataset | BatchFree | SUB | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:124 | SUB BatchFree(loader AS U64) |
| uxdataset | BatchReset | SUB | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:128 | SUB BatchReset(loader AS U64) |
| uxdataset | BatchNext | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:132 | FUNCTION BatchNext(loader AS U64) AS I32 |
| uxdataset | BatchRows | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:136 | FUNCTION BatchRows(loader AS U64) AS I32 |
| uxdataset | BatchXPtr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:140 | FUNCTION BatchXPtr(loader AS U64) AS U64 |
| uxdataset | BatchYPtr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:144 | FUNCTION BatchYPtr(loader AS U64) AS U64 |
| uxdataset | BatchGetX | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:148 | FUNCTION BatchGetX(loader AS U64, row AS I32, col AS I32) AS F64 |
| uxdataset | BatchGetY | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdataset/uxdataset.bas:152 | FUNCTION BatchGetY(loader AS U64, row AS I32, col AS I32) AS F64 |
| uxdatetime | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdatetime/uxdatetime.bas:6 | FUNCTION Version() AS STRING |
| uxdatetime | UnixMillisecondsUtc | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdatetime/uxdatetime.bas:10 | FUNCTION UnixMillisecondsUtc() AS I64 |
| uxdatetime | FileTimeUtc | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdatetime/uxdatetime.bas:14 | FUNCTION FileTimeUtc() AS U64 |
| uxdatetime | MonotonicTicks | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdatetime/uxdatetime.bas:18 | FUNCTION MonotonicTicks() AS I64 |
| uxdatetime | MonotonicFrequency | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdatetime/uxdatetime.bas:22 | FUNCTION MonotonicFrequency() AS I64 |
| uxdatetime | FormatUtc | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdatetime/uxdatetime.bas:26 | FUNCTION FormatUtc(unixMilliseconds AS I64) AS STRING |
| uxdatetime | FormatLocal | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdatetime/uxdatetime.bas:30 | FUNCTION FormatLocal(unixMilliseconds AS I64) AS STRING |
| uxdatetime | ParseUtc | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdatetime/uxdatetime.bas:34 | FUNCTION ParseUtc(iso8601 AS STRING) AS I64 |
| uxdatetime | AddMilliseconds | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdatetime/uxdatetime.bas:38 | FUNCTION AddMilliseconds(unixMilliseconds AS I64,delta AS I64) AS I64 |
| uxdatetime | DifferenceMilliseconds | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdatetime/uxdatetime.bas:42 | FUNCTION DifferenceMilliseconds(laterMilliseconds AS I64,earlierMilliseconds AS I64) AS I64 |
| uxdatetime | SleepMilliseconds | SUB | H | H | H | H | H | H | H | U | libsx/uxdatetime/uxdatetime.bas:46 | SUB SleepMilliseconds(milliseconds AS U32) |
| uxdatetime | ErrorText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxdatetime/uxdatetime.bas:50 | FUNCTION ErrorText() AS STRING |
| uxfs | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxfs/uxfs.bas:6 | FUNCTION Version() AS STRING |
| uxfs | Exists | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxfs/uxfs.bas:10 | FUNCTION Exists(path AS STRING) AS I32 |
| uxfs | FileExists | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxfs/uxfs.bas:14 | FUNCTION FileExists(path AS STRING) AS I32 |
| uxfs | DirectoryExists | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxfs/uxfs.bas:18 | FUNCTION DirectoryExists(path AS STRING) AS I32 |
| uxfs | CreateDirectory | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxfs/uxfs.bas:22 | FUNCTION CreateDirectory(path AS STRING) AS I32 |
| uxfs | CreateDirectories | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxfs/uxfs.bas:26 | FUNCTION CreateDirectories(path AS STRING) AS I32 |
| uxfs | DeleteFile | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxfs/uxfs.bas:30 | FUNCTION DeleteFile(path AS STRING) AS I32 |
| uxfs | RemoveDirectory | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxfs/uxfs.bas:34 | FUNCTION RemoveDirectory(path AS STRING) AS I32 |
| uxfs | CopyFile | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxfs/uxfs.bas:38 | FUNCTION CopyFile(source AS STRING,target AS STRING,overwrite AS I32) AS I32 |
| uxfs | Move | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxfs/uxfs.bas:42 | FUNCTION Move(source AS STRING,target AS STRING,overwrite AS I32) AS I32 |
| uxfs | FileSize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxfs/uxfs.bas:46 | FUNCTION FileSize(path AS STRING) AS I64 |
| uxfs | GetAttributes | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxfs/uxfs.bas:50 | FUNCTION GetAttributes(path AS STRING) AS U32 |
| uxfs | SetAttributes | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxfs/uxfs.bas:54 | FUNCTION SetAttributes(path AS STRING,attributes AS U32) AS I32 |
| uxfs | ReadAllText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxfs/uxfs.bas:58 | FUNCTION ReadAllText(path AS STRING) AS STRING |
| uxfs | WriteAllText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxfs/uxfs.bas:62 | FUNCTION WriteAllText(path AS STRING,text AS STRING) AS I32 |
| uxfs | AppendText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxfs/uxfs.bas:66 | FUNCTION AppendText(path AS STRING,text AS STRING) AS I32 |
| uxfs | EnumOpen | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxfs/uxfs.bas:70 | FUNCTION EnumOpen(pattern AS STRING) AS U64 |
| uxfs | EnumNext | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxfs/uxfs.bas:74 | FUNCTION EnumNext(handle AS U64) AS I32 |
| uxfs | EnumName | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxfs/uxfs.bas:78 | FUNCTION EnumName(handle AS U64) AS STRING |
| uxfs | EnumIsDirectory | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxfs/uxfs.bas:82 | FUNCTION EnumIsDirectory(handle AS U64) AS I32 |
| uxfs | EnumSize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxfs/uxfs.bas:86 | FUNCTION EnumSize(handle AS U64) AS U64 |
| uxfs | EnumClose | SUB | H | H | H | H | H | H | H | U | libsx/uxfs/uxfs.bas:90 | SUB EnumClose(handle AS U64) |
| uxfs | ErrorText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxfs/uxfs.bas:94 | FUNCTION ErrorText() AS STRING |
| uxgraph | Create | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgraph/uxgraph.bas:9 | FUNCTION Create(vertices AS I32, directed AS I32) AS U64 |
| uxgraph | Free | SUB | H | H | H | H | H | H | H | U | libsx/uxgraph/uxgraph.bas:13 | SUB Free(g AS U64) |
| uxgraph | AddVertex | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgraph/uxgraph.bas:17 | FUNCTION AddVertex(g AS U64) AS I32 |
| uxgraph | AddVertices | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgraph/uxgraph.bas:21 | FUNCTION AddVertices(g AS U64, count AS I32) AS I32 |
| uxgraph | AddEdge | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgraph/uxgraph.bas:25 | FUNCTION AddEdge(g AS U64, fromV AS I32, toV AS I32) AS I32 |
| uxgraph | VCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgraph/uxgraph.bas:29 | FUNCTION VCount(g AS U64) AS I32 |
| uxgraph | ECount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgraph/uxgraph.bas:33 | FUNCTION ECount(g AS U64) AS I32 |
| uxgraph | IsDirected | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgraph/uxgraph.bas:37 | FUNCTION IsDirected(g AS U64) AS I32 |
| uxgraph | HasEdge | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgraph/uxgraph.bas:41 | FUNCTION HasEdge(g AS U64, fromV AS I32, toV AS I32) AS I32 |
| uxgraph | Degree | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgraph/uxgraph.bas:45 | FUNCTION Degree(g AS U64, v AS I32) AS I32 |
| uxgraph | InDegree | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgraph/uxgraph.bas:49 | FUNCTION InDegree(g AS U64, v AS I32) AS I32 |
| uxgraph | OutDegree | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgraph/uxgraph.bas:53 | FUNCTION OutDegree(g AS U64, v AS I32) AS I32 |
| uxgraph | Density | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgraph/uxgraph.bas:57 | FUNCTION Density(g AS U64) AS F64 |
| uxgraph | SelfLoops | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgraph/uxgraph.bas:61 | FUNCTION SelfLoops(g AS U64) AS I32 |
| uxgraph | Components | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgraph/uxgraph.bas:65 | FUNCTION Components(g AS U64) AS I32 |
| uxgraph | IsConnected | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgraph/uxgraph.bas:69 | FUNCTION IsConnected(g AS U64) AS I32 |
| uxgraph | ShortestDistance | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgraph/uxgraph.bas:73 | FUNCTION ShortestDistance(g AS U64, source AS I32, target AS I32) AS I32 |
| uxgraph | PathExists | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgraph/uxgraph.bas:77 | FUNCTION PathExists(g AS U64, source AS I32, target AS I32) AS I32 |
| uxgraph | TriangleCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgraph/uxgraph.bas:81 | FUNCTION TriangleCount(g AS U64) AS I32 |
| uxgraph | Transitivity | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgraph/uxgraph.bas:85 | FUNCTION Transitivity(g AS U64) AS F64 |
| uxgraph | DegreeVector | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgraph/uxgraph.bas:89 | FUNCTION DegreeVector(g AS U64, mode AS I32) AS U64 |
| uxgraph | BFSDistances | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgraph/uxgraph.bas:94 | FUNCTION BFSDistances(g AS U64, source AS I32) AS U64 |
| uxgraph | VecCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgraph/uxgraph.bas:98 | FUNCTION VecCount(v AS U64) AS I32 |
| uxgraph | VecGet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgraph/uxgraph.bas:102 | FUNCTION VecGet(v AS U64, index AS I32) AS F64 |
| uxgraph | VecFree | SUB | H | H | H | H | H | H | H | U | libsx/uxgraph/uxgraph.bas:106 | SUB VecFree(v AS U64) |
| uxgraph | WriteEdgeListCSV | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgraph/uxgraph.bas:110 | FUNCTION WriteEdgeListCSV(g AS U64, path AS STRING) AS I32 |
| uxgraph | ReadEdgeListCSV | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgraph/uxgraph.bas:114 | FUNCTION ReadEdgeListCSV(path AS STRING, directed AS I32) AS U64 |
| uxgraph | MakePath | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgraph/uxgraph.bas:118 | FUNCTION MakePath(vertices AS I32, directed AS I32) AS U64 |
| uxgraph | MakeCycle | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgraph/uxgraph.bas:122 | FUNCTION MakeCycle(vertices AS I32, directed AS I32) AS U64 |
| uxgraph | MakeComplete | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgraph/uxgraph.bas:126 | FUNCTION MakeComplete(vertices AS I32, directed AS I32) AS U64 |
| uxgsl | SfAiryZeroAi | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_airy.bas:5 | FUNCTION SfAiryZeroAi(arg0 AS U32) AS F64 |
| uxgsl | SfAiryZeroAiDeriv | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_airy.bas:9 | FUNCTION SfAiryZeroAiDeriv(arg0 AS U32) AS F64 |
| uxgsl | SfAiryZeroBi | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_airy.bas:13 | FUNCTION SfAiryZeroBi(arg0 AS U32) AS F64 |
| uxgsl | SfAiryZeroBiDeriv | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_airy.bas:17 | FUNCTION SfAiryZeroBiDeriv(arg0 AS U32) AS F64 |
| uxgsl | SfBesselI0 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:5 | FUNCTION SfBesselI0(arg0 AS F64) AS F64 |
| uxgsl | SfBesselI0Scaled_Gslsf_bessel_UpperI0_scaled | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:9 | FUNCTION SfBesselI0Scaled_Gslsf_bessel_UpperI0_scaled(arg0 AS F64) AS F64 |
| uxgsl | SfBesselI1 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:13 | FUNCTION SfBesselI1(arg0 AS F64) AS F64 |
| uxgsl | SfBesselI1Scaled_Gslsf_bessel_UpperI1_scaled | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:17 | FUNCTION SfBesselI1Scaled_Gslsf_bessel_UpperI1_scaled(arg0 AS F64) AS F64 |
| uxgsl | SfBesselIn | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:21 | FUNCTION SfBesselIn(arg0 AS I32, arg1 AS F64) AS F64 |
| uxgsl | SfBesselInScaled | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:25 | FUNCTION SfBesselInScaled(arg0 AS I32, arg1 AS F64) AS F64 |
| uxgsl | SfBesselInu | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:29 | FUNCTION SfBesselInu(arg0 AS F64, arg1 AS F64) AS F64 |
| uxgsl | SfBesselInuScaled | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:33 | FUNCTION SfBesselInuScaled(arg0 AS F64, arg1 AS F64) AS F64 |
| uxgsl | SfBesselJ1_Gslsf_bessel_UpperJ1 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:37 | FUNCTION SfBesselJ1_Gslsf_bessel_UpperJ1(arg0 AS F64) AS F64 |
| uxgsl | SfBesselJn | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:41 | FUNCTION SfBesselJn(arg0 AS I32, arg1 AS F64) AS F64 |
| uxgsl | SfBesselJnu | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:45 | FUNCTION SfBesselJnu(arg0 AS F64, arg1 AS F64) AS F64 |
| uxgsl | SfBesselK0 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:49 | FUNCTION SfBesselK0(arg0 AS F64) AS F64 |
| uxgsl | SfBesselK0Scaled_Gslsf_bessel_UpperK0_scaled | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:53 | FUNCTION SfBesselK0Scaled_Gslsf_bessel_UpperK0_scaled(arg0 AS F64) AS F64 |
| uxgsl | SfBesselK1 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:57 | FUNCTION SfBesselK1(arg0 AS F64) AS F64 |
| uxgsl | SfBesselK1Scaled_Gslsf_bessel_UpperK1_scaled | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:61 | FUNCTION SfBesselK1Scaled_Gslsf_bessel_UpperK1_scaled(arg0 AS F64) AS F64 |
| uxgsl | SfBesselKn | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:65 | FUNCTION SfBesselKn(arg0 AS I32, arg1 AS F64) AS F64 |
| uxgsl | SfBesselKnScaled | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:69 | FUNCTION SfBesselKnScaled(arg0 AS I32, arg1 AS F64) AS F64 |
| uxgsl | SfBesselKnu | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:73 | FUNCTION SfBesselKnu(arg0 AS F64, arg1 AS F64) AS F64 |
| uxgsl | SfBesselKnuScaled | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:77 | FUNCTION SfBesselKnuScaled(arg0 AS F64, arg1 AS F64) AS F64 |
| uxgsl | SfBesselY0_Gslsf_bessel_UpperY0 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:81 | FUNCTION SfBesselY0_Gslsf_bessel_UpperY0(arg0 AS F64) AS F64 |
| uxgsl | SfBesselY1_Gslsf_bessel_UpperY1 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:85 | FUNCTION SfBesselY1_Gslsf_bessel_UpperY1(arg0 AS F64) AS F64 |
| uxgsl | SfBesselYn | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:89 | FUNCTION SfBesselYn(arg0 AS I32, arg1 AS F64) AS F64 |
| uxgsl | SfBesselYnu | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:93 | FUNCTION SfBesselYnu(arg0 AS F64, arg1 AS F64) AS F64 |
| uxgsl | SfBesselI0Scaled_Gslsf_bessel_i0_scaled | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:97 | FUNCTION SfBesselI0Scaled_Gslsf_bessel_i0_scaled(arg0 AS F64) AS F64 |
| uxgsl | SfBesselI1Scaled_Gslsf_bessel_i1_scaled | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:101 | FUNCTION SfBesselI1Scaled_Gslsf_bessel_i1_scaled(arg0 AS F64) AS F64 |
| uxgsl | SfBesselI2Scaled | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:105 | FUNCTION SfBesselI2Scaled(arg0 AS F64) AS F64 |
| uxgsl | SfBesselIlScaled | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:109 | FUNCTION SfBesselIlScaled(arg0 AS I32, arg1 AS F64) AS F64 |
| uxgsl | SfBesselJ0 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:113 | FUNCTION SfBesselJ0(arg0 AS F64) AS F64 |
| uxgsl | SfBesselJ1_Gslsf_bessel_j1 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:117 | FUNCTION SfBesselJ1_Gslsf_bessel_j1(arg0 AS F64) AS F64 |
| uxgsl | SfBesselJ2 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:121 | FUNCTION SfBesselJ2(arg0 AS F64) AS F64 |
| uxgsl | SfBesselJl | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:125 | FUNCTION SfBesselJl(arg0 AS I32, arg1 AS F64) AS F64 |
| uxgsl | SfBesselK0Scaled_Gslsf_bessel_k0_scaled | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:129 | FUNCTION SfBesselK0Scaled_Gslsf_bessel_k0_scaled(arg0 AS F64) AS F64 |
| uxgsl | SfBesselK1Scaled_Gslsf_bessel_k1_scaled | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:133 | FUNCTION SfBesselK1Scaled_Gslsf_bessel_k1_scaled(arg0 AS F64) AS F64 |
| uxgsl | SfBesselK2Scaled | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:137 | FUNCTION SfBesselK2Scaled(arg0 AS F64) AS F64 |
| uxgsl | SfBesselKlScaled | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:141 | FUNCTION SfBesselKlScaled(arg0 AS I32, arg1 AS F64) AS F64 |
| uxgsl | SfBesselLnKnu | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:145 | FUNCTION SfBesselLnKnu(arg0 AS F64, arg1 AS F64) AS F64 |
| uxgsl | SfBesselY0_Gslsf_bessel_y0 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:149 | FUNCTION SfBesselY0_Gslsf_bessel_y0(arg0 AS F64) AS F64 |
| uxgsl | SfBesselY1_Gslsf_bessel_y1 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:153 | FUNCTION SfBesselY1_Gslsf_bessel_y1(arg0 AS F64) AS F64 |
| uxgsl | SfBesselY2 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:157 | FUNCTION SfBesselY2(arg0 AS F64) AS F64 |
| uxgsl | SfBesselYl | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:161 | FUNCTION SfBesselYl(arg0 AS I32, arg1 AS F64) AS F64 |
| uxgsl | SfBesselZeroJ0 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:165 | FUNCTION SfBesselZeroJ0(arg0 AS U32) AS F64 |
| uxgsl | SfBesselZeroJ1 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:169 | FUNCTION SfBesselZeroJ1(arg0 AS U32) AS F64 |
| uxgsl | SfBesselZeroJnu | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_bessel.bas:173 | FUNCTION SfBesselZeroJnu(arg0 AS F64, arg1 AS U32) AS F64 |
| uxgsl | SfHydrogenicR | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_coulomb.bas:5 | FUNCTION SfHydrogenicR(arg0 AS I32, arg1 AS I32, arg2 AS F64, arg3 AS F64) AS F64 |
| uxgsl | SfCoupling6j | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_coupling.bas:5 | FUNCTION SfCoupling6j(arg0 AS I32, arg1 AS I32, arg2 AS I32, arg3 AS I32, arg4 AS I32, arg5 AS I32) AS F64 |
| uxgsl | SfCoupling6jINCORRECT | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_coupling.bas:9 | FUNCTION SfCoupling6jINCORRECT(arg0 AS I32, arg1 AS I32, arg2 AS I32, arg3 AS I32, arg4 AS I32, arg5 AS I32) AS F64 |
| uxgsl | SfCoupling9j | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_coupling.bas:13 | FUNCTION SfCoupling9j(arg0 AS I32, arg1 AS I32, arg2 AS I32, arg3 AS I32, arg4 AS I32, arg5 AS I32, arg6 AS I32, arg7 AS I32, arg8 AS I32) AS F64 |
| uxgsl | SfCouplingRacahW | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_coupling.bas:17 | FUNCTION SfCouplingRacahW(arg0 AS I32, arg1 AS I32, arg2 AS I32, arg3 AS I32, arg4 AS I32, arg5 AS I32) AS F64 |
| uxgsl | SfDebye2 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_debye.bas:5 | FUNCTION SfDebye2(arg0 AS F64) AS F64 |
| uxgsl | SfDebye3 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_debye.bas:9 | FUNCTION SfDebye3(arg0 AS F64) AS F64 |
| uxgsl | SfDebye4 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_debye.bas:13 | FUNCTION SfDebye4(arg0 AS F64) AS F64 |
| uxgsl | SfDebye5 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_debye.bas:17 | FUNCTION SfDebye5(arg0 AS F64) AS F64 |
| uxgsl | SfDebye6 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_debye.bas:21 | FUNCTION SfDebye6(arg0 AS F64) AS F64 |
| uxgsl | SfErf | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_erf.bas:5 | FUNCTION SfErf(arg0 AS F64) AS F64 |
| uxgsl | SfErfQ | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_erf.bas:9 | FUNCTION SfErfQ(arg0 AS F64) AS F64 |
| uxgsl | SfErfZ | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_erf.bas:13 | FUNCTION SfErfZ(arg0 AS F64) AS F64 |
| uxgsl | SfHazard | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_erf.bas:17 | FUNCTION SfHazard(arg0 AS F64) AS F64 |
| uxgsl | SfLogErfc | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_erf.bas:21 | FUNCTION SfLogErfc(arg0 AS F64) AS F64 |
| uxgsl | SfExpMult | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_exp.bas:5 | FUNCTION SfExpMult(arg0 AS F64, arg1 AS F64) AS F64 |
| uxgsl | SfExpm1 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_exp.bas:9 | FUNCTION SfExpm1(arg0 AS F64) AS F64 |
| uxgsl | SfExprel | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_exp.bas:13 | FUNCTION SfExprel(arg0 AS F64) AS F64 |
| uxgsl | SfExprel2 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_exp.bas:17 | FUNCTION SfExprel2(arg0 AS F64) AS F64 |
| uxgsl | SfExprelN | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_exp.bas:21 | FUNCTION SfExprelN(arg0 AS I32, arg1 AS F64) AS F64 |
| uxgsl | SfChi | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_expint.bas:5 | FUNCTION SfChi(arg0 AS F64) AS F64 |
| uxgsl | SfCi | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_expint.bas:9 | FUNCTION SfCi(arg0 AS F64) AS F64 |
| uxgsl | SfShi | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_expint.bas:13 | FUNCTION SfShi(arg0 AS F64) AS F64 |
| uxgsl | SfSi | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_expint.bas:17 | FUNCTION SfSi(arg0 AS F64) AS F64 |
| uxgsl | SfAtanint | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_expint.bas:21 | FUNCTION SfAtanint(arg0 AS F64) AS F64 |
| uxgsl | SfExpint3 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_expint.bas:25 | FUNCTION SfExpint3(arg0 AS F64) AS F64 |
| uxgsl | SfExpintE1Scaled | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_expint.bas:29 | FUNCTION SfExpintE1Scaled(arg0 AS F64) AS F64 |
| uxgsl | SfExpintE2 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_expint.bas:33 | FUNCTION SfExpintE2(arg0 AS F64) AS F64 |
| uxgsl | SfExpintE2Scaled | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_expint.bas:37 | FUNCTION SfExpintE2Scaled(arg0 AS F64) AS F64 |
| uxgsl | SfExpintEi | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_expint.bas:41 | FUNCTION SfExpintEi(arg0 AS F64) AS F64 |
| uxgsl | SfExpintEiScaled | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_expint.bas:45 | FUNCTION SfExpintEiScaled(arg0 AS F64) AS F64 |
| uxgsl | SfExpintEn | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_expint.bas:49 | FUNCTION SfExpintEn(arg0 AS I32, arg1 AS F64) AS F64 |
| uxgsl | SfExpintEnScaled | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_expint.bas:53 | FUNCTION SfExpintEnScaled(arg0 AS I32, arg1 AS F64) AS F64 |
| uxgsl | SfFermiDirac0 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_fermi_dirac.bas:5 | FUNCTION SfFermiDirac0(arg0 AS F64) AS F64 |
| uxgsl | SfFermiDirac1 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_fermi_dirac.bas:9 | FUNCTION SfFermiDirac1(arg0 AS F64) AS F64 |
| uxgsl | SfFermiDirac2 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_fermi_dirac.bas:13 | FUNCTION SfFermiDirac2(arg0 AS F64) AS F64 |
| uxgsl | SfFermiDirac3half | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_fermi_dirac.bas:17 | FUNCTION SfFermiDirac3half(arg0 AS F64) AS F64 |
| uxgsl | SfFermiDiracHalf | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_fermi_dirac.bas:21 | FUNCTION SfFermiDiracHalf(arg0 AS F64) AS F64 |
| uxgsl | SfFermiDiracInc0 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_fermi_dirac.bas:25 | FUNCTION SfFermiDiracInc0(arg0 AS F64, arg1 AS F64) AS F64 |
| uxgsl | SfFermiDiracInt | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_fermi_dirac.bas:29 | FUNCTION SfFermiDiracInt(arg0 AS I32, arg1 AS F64) AS F64 |
| uxgsl | SfFermiDiracMhalf | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_fermi_dirac.bas:33 | FUNCTION SfFermiDiracMhalf(arg0 AS F64) AS F64 |
| uxgsl | SfBeta | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_gamma.bas:5 | FUNCTION SfBeta(arg0 AS F64, arg1 AS F64) AS F64 |
| uxgsl | SfBetaInc | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_gamma.bas:9 | FUNCTION SfBetaInc(arg0 AS F64, arg1 AS F64, arg2 AS F64) AS F64 |
| uxgsl | SfChoose | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_gamma.bas:13 | FUNCTION SfChoose(arg0 AS U32, arg1 AS U32) AS F64 |
| uxgsl | SfDoublefact | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_gamma.bas:17 | FUNCTION SfDoublefact(arg0 AS U32) AS F64 |
| uxgsl | SfFact | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_gamma.bas:21 | FUNCTION SfFact(arg0 AS U32) AS F64 |
| uxgsl | SfGamma | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_gamma.bas:25 | FUNCTION SfGamma(arg0 AS F64) AS F64 |
| uxgsl | SfGammaInc | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_gamma.bas:29 | FUNCTION SfGammaInc(arg0 AS F64, arg1 AS F64) AS F64 |
| uxgsl | SfGammaIncP | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_gamma.bas:33 | FUNCTION SfGammaIncP(arg0 AS F64, arg1 AS F64) AS F64 |
| uxgsl | SfGammaIncQ | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_gamma.bas:37 | FUNCTION SfGammaIncQ(arg0 AS F64, arg1 AS F64) AS F64 |
| uxgsl | SfGammainv | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_gamma.bas:41 | FUNCTION SfGammainv(arg0 AS F64) AS F64 |
| uxgsl | SfGammastar | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_gamma.bas:45 | FUNCTION SfGammastar(arg0 AS F64) AS F64 |
| uxgsl | SfLnbeta | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_gamma.bas:49 | FUNCTION SfLnbeta(arg0 AS F64, arg1 AS F64) AS F64 |
| uxgsl | SfLnchoose | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_gamma.bas:53 | FUNCTION SfLnchoose(arg0 AS U32, arg1 AS U32) AS F64 |
| uxgsl | SfLndoublefact | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_gamma.bas:57 | FUNCTION SfLndoublefact(arg0 AS U32) AS F64 |
| uxgsl | SfLnfact | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_gamma.bas:61 | FUNCTION SfLnfact(arg0 AS U32) AS F64 |
| uxgsl | SfLnpoch | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_gamma.bas:65 | FUNCTION SfLnpoch(arg0 AS F64, arg1 AS F64) AS F64 |
| uxgsl | SfPoch | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_gamma.bas:69 | FUNCTION SfPoch(arg0 AS F64, arg1 AS F64) AS F64 |
| uxgsl | SfPochrel | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_gamma.bas:73 | FUNCTION SfPochrel(arg0 AS F64, arg1 AS F64) AS F64 |
| uxgsl | SfTaylorcoeff | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_gamma.bas:77 | FUNCTION SfTaylorcoeff(arg0 AS I32, arg1 AS F64) AS F64 |
| uxgsl | SfGegenpoly2 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_gegenbauer.bas:5 | FUNCTION SfGegenpoly2(arg0 AS F64, arg1 AS F64) AS F64 |
| uxgsl | SfGegenpoly3 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_gegenbauer.bas:9 | FUNCTION SfGegenpoly3(arg0 AS F64, arg1 AS F64) AS F64 |
| uxgsl | SfGegenpolyN | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_gegenbauer.bas:13 | FUNCTION SfGegenpolyN(arg0 AS I32, arg1 AS F64, arg2 AS F64) AS F64 |
| uxgsl | SfHermite | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_hermite.bas:5 | FUNCTION SfHermite(arg0 AS I32, arg1 AS F64) AS F64 |
| uxgsl | SfHermiteDeriv | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_hermite.bas:9 | FUNCTION SfHermiteDeriv(arg0 AS I32, arg1 AS I32, arg2 AS F64) AS F64 |
| uxgsl | SfHermiteFunc | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_hermite.bas:13 | FUNCTION SfHermiteFunc(arg0 AS I32, arg1 AS F64) AS F64 |
| uxgsl | SfHermiteFuncDer | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_hermite.bas:17 | FUNCTION SfHermiteFuncDer(arg0 AS I32, arg1 AS I32, arg2 AS F64) AS F64 |
| uxgsl | SfHermiteFuncFast | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_hermite.bas:21 | FUNCTION SfHermiteFuncFast(arg0 AS I32, arg1 AS F64) AS F64 |
| uxgsl | SfHermiteFuncZero | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_hermite.bas:25 | FUNCTION SfHermiteFuncZero(arg0 AS I32, arg1 AS I32) AS F64 |
| uxgsl | SfHermitePhys | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_hermite.bas:29 | FUNCTION SfHermitePhys(arg0 AS I32, arg1 AS F64) AS F64 |
| uxgsl | SfHermitePhysDer | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_hermite.bas:33 | FUNCTION SfHermitePhysDer(arg0 AS I32, arg1 AS I32, arg2 AS F64) AS F64 |
| uxgsl | SfHermitePhysZero | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_hermite.bas:37 | FUNCTION SfHermitePhysZero(arg0 AS I32, arg1 AS I32) AS F64 |
| uxgsl | SfHermiteProbDer | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_hermite.bas:41 | FUNCTION SfHermiteProbDer(arg0 AS I32, arg1 AS I32, arg2 AS F64) AS F64 |
| uxgsl | SfHermiteProbDeriv | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_hermite.bas:45 | FUNCTION SfHermiteProbDeriv(arg0 AS I32, arg1 AS I32, arg2 AS F64) AS F64 |
| uxgsl | SfHermiteProbZero | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_hermite.bas:49 | FUNCTION SfHermiteProbZero(arg0 AS I32, arg1 AS I32) AS F64 |
| uxgsl | SfHermiteZero | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_hermite.bas:53 | FUNCTION SfHermiteZero(arg0 AS I32, arg1 AS I32) AS F64 |
| uxgsl | SfHyperg1F1 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_hyperg.bas:5 | FUNCTION SfHyperg1F1(arg0 AS F64, arg1 AS F64, arg2 AS F64) AS F64 |
| uxgsl | SfHyperg1F1Int | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_hyperg.bas:9 | FUNCTION SfHyperg1F1Int(arg0 AS I32, arg1 AS I32, arg2 AS F64) AS F64 |
| uxgsl | SfHyperg2F0 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_hyperg.bas:13 | FUNCTION SfHyperg2F0(arg0 AS F64, arg1 AS F64, arg2 AS F64) AS F64 |
| uxgsl | SfHyperg2F1 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_hyperg.bas:17 | FUNCTION SfHyperg2F1(arg0 AS F64, arg1 AS F64, arg2 AS F64, arg3 AS F64) AS F64 |
| uxgsl | SfHyperg2F1Conj | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_hyperg.bas:21 | FUNCTION SfHyperg2F1Conj(arg0 AS F64, arg1 AS F64, arg2 AS F64, arg3 AS F64) AS F64 |
| uxgsl | SfHyperg2F1ConjRenorm | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_hyperg.bas:25 | FUNCTION SfHyperg2F1ConjRenorm(arg0 AS F64, arg1 AS F64, arg2 AS F64, arg3 AS F64) AS F64 |
| uxgsl | SfHyperg2F1Renorm | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_hyperg.bas:29 | FUNCTION SfHyperg2F1Renorm(arg0 AS F64, arg1 AS F64, arg2 AS F64, arg3 AS F64) AS F64 |
| uxgsl | SfHypergU | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_hyperg.bas:33 | FUNCTION SfHypergU(arg0 AS F64, arg1 AS F64, arg2 AS F64) AS F64 |
| uxgsl | SfHypergUInt | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_hyperg.bas:37 | FUNCTION SfHypergUInt(arg0 AS I32, arg1 AS I32, arg2 AS F64) AS F64 |
| uxgsl | SfLaguerre2 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_laguerre.bas:5 | FUNCTION SfLaguerre2(arg0 AS F64, arg1 AS F64) AS F64 |
| uxgsl | SfLaguerre3 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_laguerre.bas:9 | FUNCTION SfLaguerre3(arg0 AS F64, arg1 AS F64) AS F64 |
| uxgsl | SfLaguerreN | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_laguerre.bas:13 | FUNCTION SfLaguerreN(arg0 AS I32, arg1 AS F64, arg2 AS F64) AS F64 |
| uxgsl | SfLambertWm1 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_lambert.bas:5 | FUNCTION SfLambertWm1(arg0 AS F64) AS F64 |
| uxgsl | SfConicalP0 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_legendre.bas:5 | FUNCTION SfConicalP0(arg0 AS F64, arg1 AS F64) AS F64 |
| uxgsl | SfConicalP1 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_legendre.bas:9 | FUNCTION SfConicalP1(arg0 AS F64, arg1 AS F64) AS F64 |
| uxgsl | SfConicalPCylReg | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_legendre.bas:13 | FUNCTION SfConicalPCylReg(arg0 AS I32, arg1 AS F64, arg2 AS F64) AS F64 |
| uxgsl | SfConicalPHalf | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_legendre.bas:17 | FUNCTION SfConicalPHalf(arg0 AS F64, arg1 AS F64) AS F64 |
| uxgsl | SfConicalPMhalf | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_legendre.bas:21 | FUNCTION SfConicalPMhalf(arg0 AS F64, arg1 AS F64) AS F64 |
| uxgsl | SfConicalPSphReg | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_legendre.bas:25 | FUNCTION SfConicalPSphReg(arg0 AS I32, arg1 AS F64, arg2 AS F64) AS F64 |
| uxgsl | SfLegendreH3d | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_legendre.bas:29 | FUNCTION SfLegendreH3d(arg0 AS I32, arg1 AS F64, arg2 AS F64) AS F64 |
| uxgsl | SfLegendreH3d0 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_legendre.bas:33 | FUNCTION SfLegendreH3d0(arg0 AS F64, arg1 AS F64) AS F64 |
| uxgsl | SfLegendreH3d1 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_legendre.bas:37 | FUNCTION SfLegendreH3d1(arg0 AS F64, arg1 AS F64) AS F64 |
| uxgsl | SfLegendreP1 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_legendre.bas:41 | FUNCTION SfLegendreP1(arg0 AS F64) AS F64 |
| uxgsl | SfLegendreP2 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_legendre.bas:45 | FUNCTION SfLegendreP2(arg0 AS F64) AS F64 |
| uxgsl | SfLegendreP3 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_legendre.bas:49 | FUNCTION SfLegendreP3(arg0 AS F64) AS F64 |
| uxgsl | SfLegendrePlm | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_legendre.bas:53 | FUNCTION SfLegendrePlm(arg0 AS I32, arg1 AS I32, arg2 AS F64) AS F64 |
| uxgsl | SfLegendreQ0 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_legendre.bas:57 | FUNCTION SfLegendreQ0(arg0 AS F64) AS F64 |
| uxgsl | SfLegendreQ1 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_legendre.bas:61 | FUNCTION SfLegendreQ1(arg0 AS F64) AS F64 |
| uxgsl | SfLegendreQl | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_legendre.bas:65 | FUNCTION SfLegendreQl(arg0 AS I32, arg1 AS F64) AS F64 |
| uxgsl | SfLegendreSphPlm | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_legendre.bas:69 | FUNCTION SfLegendreSphPlm(arg0 AS I32, arg1 AS I32, arg2 AS F64) AS F64 |
| uxgsl | SfLog1plusx | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_log.bas:5 | FUNCTION SfLog1plusx(arg0 AS F64) AS F64 |
| uxgsl | SfLog1plusxMx | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_log.bas:9 | FUNCTION SfLog1plusxMx(arg0 AS F64) AS F64 |
| uxgsl | SfLogAbs | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_log.bas:13 | FUNCTION SfLogAbs(arg0 AS F64) AS F64 |
| uxgsl | SfPsi | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_psi.bas:5 | FUNCTION SfPsi(arg0 AS F64) AS F64 |
| uxgsl | SfPsi1 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_psi.bas:9 | FUNCTION SfPsi1(arg0 AS F64) AS F64 |
| uxgsl | SfPsi1Int | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_psi.bas:13 | FUNCTION SfPsi1Int(arg0 AS I32) AS F64 |
| uxgsl | SfPsi1piy | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_psi.bas:17 | FUNCTION SfPsi1piy(arg0 AS F64) AS F64 |
| uxgsl | SfPsiN | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_psi.bas:21 | FUNCTION SfPsiN(arg0 AS I32, arg1 AS F64) AS F64 |
| uxgsl | SfCosPi | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_sincos_pi.bas:5 | FUNCTION SfCosPi(arg0 AS F64) AS F64 |
| uxgsl | SfSynchrotron2 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_synchrotron.bas:5 | FUNCTION SfSynchrotron2(arg0 AS F64) AS F64 |
| uxgsl | SfTransport3 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_transport.bas:5 | FUNCTION SfTransport3(arg0 AS F64) AS F64 |
| uxgsl | SfTransport4 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_transport.bas:9 | FUNCTION SfTransport4(arg0 AS F64) AS F64 |
| uxgsl | SfTransport5 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_transport.bas:13 | FUNCTION SfTransport5(arg0 AS F64) AS F64 |
| uxgsl | SfCos | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_trig.bas:5 | FUNCTION SfCos(arg0 AS F64) AS F64 |
| uxgsl | SfHypot | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_trig.bas:9 | FUNCTION SfHypot(arg0 AS F64, arg1 AS F64) AS F64 |
| uxgsl | SfLncosh | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_trig.bas:13 | FUNCTION SfLncosh(arg0 AS F64) AS F64 |
| uxgsl | SfLnsinh | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_trig.bas:17 | FUNCTION SfLnsinh(arg0 AS F64) AS F64 |
| uxgsl | SfSinc | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_trig.bas:21 | FUNCTION SfSinc(arg0 AS F64) AS F64 |
| uxgsl | SfEta | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_zeta.bas:5 | FUNCTION SfEta(arg0 AS F64) AS F64 |
| uxgsl | SfEtaInt | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_zeta.bas:9 | FUNCTION SfEtaInt(arg0 AS I32) AS F64 |
| uxgsl | SfHzeta | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_zeta.bas:13 | FUNCTION SfHzeta(arg0 AS F64, arg1 AS F64) AS F64 |
| uxgsl | SfZeta | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_zeta.bas:17 | FUNCTION SfZeta(arg0 AS F64) AS F64 |
| uxgsl | SfZetam1 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_zeta.bas:21 | FUNCTION SfZetam1(arg0 AS F64) AS F64 |
| uxgsl | SfZetam1Int | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/generated/modules/gsl_sf_zeta.bas:25 | FUNCTION SfZetam1Int(arg0 AS I32) AS F64 |
| uxgsl | ApiVersion | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:15 | FUNCTION ApiVersion() AS I32 |
| uxgsl | Available | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:19 | FUNCTION Available() AS I32 |
| uxgsl | GslVersion | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:23 | FUNCTION GslVersion() AS STRING |
| uxgsl | SelfTest | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:27 | FUNCTION SelfTest() AS I32 |
| uxgsl | LastStatus | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:31 | FUNCTION LastStatus() AS I32 |
| uxgsl | LastGslStatus | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:35 | FUNCTION LastGslStatus() AS I32 |
| uxgsl | LastError | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:39 | FUNCTION LastError() AS STRING |
| uxgsl | StatusText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:43 | FUNCTION StatusText(status AS I32) AS STRING |
| uxgsl | BesselJ0 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:47 | FUNCTION BesselJ0(x AS F64) AS F64 |
| uxgsl | BesselJ1 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:51 | FUNCTION BesselJ1(x AS F64) AS F64 |
| uxgsl | BesselY0 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:55 | FUNCTION BesselY0(x AS F64) AS F64 |
| uxgsl | Gamma | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:59 | FUNCTION Gamma(x AS F64) AS F64 |
| uxgsl | LnGamma | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:63 | FUNCTION LnGamma(x AS F64) AS F64 |
| uxgsl | Erf | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:67 | FUNCTION Erf(x AS F64) AS F64 |
| uxgsl | GaussianPdf | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:71 | FUNCTION GaussianPdf(x AS F64, sigma AS F64) AS F64 |
| uxgsl | RngCreate | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:75 | FUNCTION RngCreate(seed AS U64) AS U64 |
| uxgsl | RngFree | SUB | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:79 | SUB RngFree(handle AS U64) |
| uxgsl | RngUniform | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:83 | FUNCTION RngUniform(handle AS U64) AS F64 |
| uxgsl | RngGaussian | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:87 | FUNCTION RngGaussian(handle AS U64, sigma AS F64) AS F64 |
| uxgsl | VectorCreate | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:91 | FUNCTION VectorCreate(count AS I32) AS U64 |
| uxgsl | VectorFree | SUB | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:95 | SUB VectorFree(handle AS U64) |
| uxgsl | VectorSize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:99 | FUNCTION VectorSize(handle AS U64) AS I32 |
| uxgsl | VectorSet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:103 | FUNCTION VectorSet(handle AS U64, index AS I32, value AS F64) AS I32 |
| uxgsl | VectorGet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:107 | FUNCTION VectorGet(handle AS U64, index AS I32) AS F64 |
| uxgsl | VectorMean | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:111 | FUNCTION VectorMean(handle AS U64) AS F64 |
| uxgsl | VectorStandardDeviation | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:115 | FUNCTION VectorStandardDeviation(handle AS U64) AS F64 |
| uxgsl | VectorVariance | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:119 | FUNCTION VectorVariance(handle AS U64) AS F64 |
| uxgsl | MatrixCreate | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:125 | FUNCTION MatrixCreate(rows AS I32, columns AS I32) AS U64 |
| uxgsl | MatrixFree | SUB | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:129 | SUB MatrixFree(handle AS U64) |
| uxgsl | MatrixRows | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:133 | FUNCTION MatrixRows(handle AS U64) AS I32 |
| uxgsl | MatrixColumns | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:137 | FUNCTION MatrixColumns(handle AS U64) AS I32 |
| uxgsl | MatrixSet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:141 | FUNCTION MatrixSet(handle AS U64, row AS I32, column AS I32, value AS F64) AS I32 |
| uxgsl | MatrixGet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:145 | FUNCTION MatrixGet(handle AS U64, row AS I32, column AS I32) AS F64 |
| uxgsl | MatrixSetZero | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:149 | FUNCTION MatrixSetZero(handle AS U64) AS I32 |
| uxgsl | MatrixSetIdentity | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:153 | FUNCTION MatrixSetIdentity(handle AS U64) AS I32 |
| uxgsl | MatrixMultiply | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:157 | FUNCTION MatrixMultiply(leftHandle AS U64, rightHandle AS U64, outputHandle AS U64) AS I32 |
| uxgsl | IntegrationWorkspaceCreate | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:164 | FUNCTION IntegrationWorkspaceCreate(limit AS I32) AS U64 |
| uxgsl | IntegrationWorkspaceFree | SUB | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:168 | SUB IntegrationWorkspaceFree(handle AS U64) |
| uxgsl | IntegrateQag | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:172 | FUNCTION IntegrateQag(callbackAddress AS PTR, userData AS PTR, lower AS F64, upper AS F64, absoluteTolerance AS F64, relativeTolerance AS F64, limit AS I32, key AS I32, workspaceHandle AS U64) AS F64 |
| uxgsl | LastEstimatedError | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:176 | FUNCTION LastEstimatedError() AS F64 |
| uxgsl | RootBisectionCreate | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:182 | FUNCTION RootBisectionCreate() AS U64 |
| uxgsl | RootBisectionFree | SUB | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:186 | SUB RootBisectionFree(handle AS U64) |
| uxgsl | RootBisectionSet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:190 | FUNCTION RootBisectionSet(handle AS U64, callbackAddress AS PTR, userData AS PTR, lower AS F64, upper AS F64) AS I32 |
| uxgsl | RootBisectionIterate | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:194 | FUNCTION RootBisectionIterate(handle AS U64) AS I32 |
| uxgsl | RootBisectionRoot | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:198 | FUNCTION RootBisectionRoot(handle AS U64) AS F64 |
| uxgsl | RootBisectionLower | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:202 | FUNCTION RootBisectionLower(handle AS U64) AS F64 |
| uxgsl | RootBisectionUpper | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:206 | FUNCTION RootBisectionUpper(handle AS U64) AS F64 |
| uxgsl | RootBisectionIntervalConverged | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:210 | FUNCTION RootBisectionIntervalConverged(handle AS U64, absoluteTolerance AS F64, relativeTolerance AS F64) AS I32 |
| uxgsl | ComplexCreate | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:216 | FUNCTION ComplexCreate(real AS F64, imaginary AS F64) AS U64 |
| uxgsl | ComplexFree | SUB | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:220 | SUB ComplexFree(handle AS U64) |
| uxgsl | ComplexReal | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:224 | FUNCTION ComplexReal(handle AS U64) AS F64 |
| uxgsl | ComplexImaginary | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:228 | FUNCTION ComplexImaginary(handle AS U64) AS F64 |
| uxgsl | ComplexAbs | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:232 | FUNCTION ComplexAbs(handle AS U64) AS F64 |
| uxgsl | ComplexAdd | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:236 | FUNCTION ComplexAdd(leftHandle AS U64, rightHandle AS U64, outputHandle AS U64) AS I32 |
| uxgsl | ComplexMultiply | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:240 | FUNCTION ComplexMultiply(leftHandle AS U64, rightHandle AS U64, outputHandle AS U64) AS I32 |
| uxgsl | GslSymbol | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:248 | FUNCTION GslSymbol(symbolName AS STRING) AS U64 |
| uxgsl | CblasSymbol | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:252 | FUNCTION CblasSymbol(symbolName AS STRING) AS U64 |
| uxgsl | GslCallNew | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:256 | FUNCTION GslCallNew(symbolName AS STRING, returnKind AS I32, isVariadic AS I32, fixedArgumentCount AS I32) AS U64 |
| uxgsl | CblasCallNew | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxgsl/uxgsl.bas:260 | FUNCTION CblasCallNew(symbolName AS STRING, returnKind AS I32, isVariadic AS I32, fixedArgumentCount AS I32) AS U64 |
| uxhttp | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxhttp/uxhttp.bas:3 | FUNCTION Version() AS STRING |
| uxhttp | Open | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxhttp/uxhttp.bas:7 | FUNCTION Open() AS U64 |
| uxhttp | Close | SUB | H | H | H | H | H | H | H | U | libsx/uxhttp/uxhttp.bas:11 | SUB Close(h AS U64) |
| uxhttp | SetUrl | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxhttp/uxhttp.bas:15 | FUNCTION SetUrl(h AS U64, url AS STRING) AS I32 |
| uxhttp | SetMethod | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxhttp/uxhttp.bas:19 | FUNCTION SetMethod(h AS U64, methodName AS STRING) AS I32 |
| uxhttp | AddHeader | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxhttp/uxhttp.bas:23 | FUNCTION AddHeader(h AS U64, header AS STRING) AS I32 |
| uxhttp | SetBody | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxhttp/uxhttp.bas:27 | FUNCTION SetBody(h AS U64, body AS STRING) AS I32 |
| uxhttp | SetTimeout | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxhttp/uxhttp.bas:31 | FUNCTION SetTimeout(h AS U64, timeoutMs AS I64) AS I32 |
| uxhttp | FollowRedirects | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxhttp/uxhttp.bas:35 | FUNCTION FollowRedirects(h AS U64, enabled AS I32) AS I32 |
| uxhttp | Perform | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxhttp/uxhttp.bas:39 | FUNCTION Perform(h AS U64) AS I32 |
| uxhttp | Status | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxhttp/uxhttp.bas:43 | FUNCTION Status(h AS U64) AS I64 |
| uxhttp | ResponseText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxhttp/uxhttp.bas:47 | FUNCTION ResponseText(h AS U64) AS STRING |
| uxhttp | ResponseSize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxhttp/uxhttp.bas:51 | FUNCTION ResponseSize(h AS U64) AS U64 |
| uxhttp | SaveResponse | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxhttp/uxhttp.bas:55 | FUNCTION SaveResponse(h AS U64, path AS STRING) AS I32 |
| uxhttp | ErrorText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxhttp/uxhttp.bas:59 | FUNCTION ErrorText(h AS U64) AS STRING |
| uxhttp | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxhttp/uxhttp_easy.bas:3 | FUNCTION Version() AS STRING |
| uxhttp | Open | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxhttp/uxhttp_easy.bas:7 | FUNCTION Open() AS U64 |
| uxhttp | Close | SUB | H | H | H | H | H | H | H | U | libsx/uxhttp/uxhttp_easy.bas:11 | SUB Close(h AS U64) |
| uxhttp | SetUrl | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxhttp/uxhttp_easy.bas:15 | FUNCTION SetUrl(h AS U64, url AS STRING) AS I32 |
| uxhttp | SetMethod | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxhttp/uxhttp_easy.bas:19 | FUNCTION SetMethod(h AS U64, methodName AS STRING) AS I32 |
| uxhttp | AddHeader | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxhttp/uxhttp_easy.bas:23 | FUNCTION AddHeader(h AS U64, header AS STRING) AS I32 |
| uxhttp | SetBody | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxhttp/uxhttp_easy.bas:27 | FUNCTION SetBody(h AS U64, body AS STRING) AS I32 |
| uxhttp | SetTimeout | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxhttp/uxhttp_easy.bas:31 | FUNCTION SetTimeout(h AS U64, timeoutMs AS I64) AS I32 |
| uxhttp | FollowRedirects | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxhttp/uxhttp_easy.bas:35 | FUNCTION FollowRedirects(h AS U64, enabled AS I32) AS I32 |
| uxhttp | Perform | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxhttp/uxhttp_easy.bas:39 | FUNCTION Perform(h AS U64) AS I32 |
| uxhttp | Status | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxhttp/uxhttp_easy.bas:43 | FUNCTION Status(h AS U64) AS I64 |
| uxhttp | ResponseText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxhttp/uxhttp_easy.bas:47 | FUNCTION ResponseText(h AS U64) AS STRING |
| uxhttp | ResponseSize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxhttp/uxhttp_easy.bas:51 | FUNCTION ResponseSize(h AS U64) AS U64 |
| uxhttp | SaveResponse | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxhttp/uxhttp_easy.bas:55 | FUNCTION SaveResponse(h AS U64, path AS STRING) AS I32 |
| uxhttp | ErrorText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxhttp/uxhttp_easy.bas:59 | FUNCTION ErrorText(h AS U64) AS STRING |
| uxjson | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjson/uxjson.bas:3 | FUNCTION Version() AS STRING |
| uxjson | Parse | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjson/uxjson.bas:7 | FUNCTION Parse(text AS STRING) AS U64 |
| uxjson | Free | SUB | H | H | H | H | H | H | H | U | libsx/uxjson/uxjson.bas:11 | SUB Free(doc AS U64) |
| uxjson | Root | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjson/uxjson.bas:15 | FUNCTION Root(doc AS U64) AS U64 |
| uxjson | PointerGet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjson/uxjson.bas:19 | FUNCTION PointerGet(doc AS U64, pointer AS STRING) AS U64 |
| uxjson | ObjectGet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjson/uxjson.bas:23 | FUNCTION ObjectGet(value AS U64, key AS STRING) AS U64 |
| uxjson | ArrayGet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjson/uxjson.bas:27 | FUNCTION ArrayGet(value AS U64, index0 AS U64) AS U64 |
| uxjson | ArraySize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjson/uxjson.bas:31 | FUNCTION ArraySize(value AS U64) AS U64 |
| uxjson | ValueType | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjson/uxjson.bas:35 | FUNCTION ValueType(value AS U64) AS I32 |
| uxjson | GetString | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjson/uxjson.bas:39 | FUNCTION GetString(value AS U64) AS STRING |
| uxjson | GetI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjson/uxjson.bas:43 | FUNCTION GetI64(value AS U64) AS I64 |
| uxjson | GetU64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjson/uxjson.bas:47 | FUNCTION GetU64(value AS U64) AS U64 |
| uxjson | GetF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjson/uxjson.bas:51 | FUNCTION GetF64(value AS U64) AS F64 |
| uxjson | GetBoolean | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjson/uxjson.bas:55 | FUNCTION GetBoolean(value AS U64) AS I32 |
| uxjson | Write | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjson/uxjson.bas:59 | FUNCTION Write(doc AS U64, pretty AS I32) AS STRING |
| uxjson | ErrorText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjson/uxjson.bas:63 | FUNCTION ErrorText() AS STRING |
| uxjson | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjson/uxjson_easy.bas:3 | FUNCTION Version() AS STRING |
| uxjson | Parse | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjson/uxjson_easy.bas:7 | FUNCTION Parse(text AS STRING) AS U64 |
| uxjson | Free | SUB | H | H | H | H | H | H | H | U | libsx/uxjson/uxjson_easy.bas:11 | SUB Free(doc AS U64) |
| uxjson | Root | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjson/uxjson_easy.bas:15 | FUNCTION Root(doc AS U64) AS U64 |
| uxjson | PointerGet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjson/uxjson_easy.bas:19 | FUNCTION PointerGet(doc AS U64, pointer AS STRING) AS U64 |
| uxjson | ObjectGet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjson/uxjson_easy.bas:23 | FUNCTION ObjectGet(value AS U64, key AS STRING) AS U64 |
| uxjson | ArrayGet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjson/uxjson_easy.bas:27 | FUNCTION ArrayGet(value AS U64, index0 AS U64) AS U64 |
| uxjson | ArraySize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjson/uxjson_easy.bas:31 | FUNCTION ArraySize(value AS U64) AS U64 |
| uxjson | ValueType | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjson/uxjson_easy.bas:35 | FUNCTION ValueType(value AS U64) AS I32 |
| uxjson | GetString | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjson/uxjson_easy.bas:39 | FUNCTION GetString(value AS U64) AS STRING |
| uxjson | GetI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjson/uxjson_easy.bas:43 | FUNCTION GetI64(value AS U64) AS I64 |
| uxjson | GetU64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjson/uxjson_easy.bas:47 | FUNCTION GetU64(value AS U64) AS U64 |
| uxjson | GetF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjson/uxjson_easy.bas:51 | FUNCTION GetF64(value AS U64) AS F64 |
| uxjson | GetBoolean | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjson/uxjson_easy.bas:55 | FUNCTION GetBoolean(value AS U64) AS I32 |
| uxjson | Write | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjson/uxjson_easy.bas:59 | FUNCTION Write(doc AS U64, pretty AS I32) AS STRING |
| uxjson | ErrorText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjson/uxjson_easy.bas:63 | FUNCTION ErrorText() AS STRING |
| uxjsruntime | JsRuntimeApiVersion | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjsruntime/uxjsruntime.bas:1 | FUNCTION JsRuntimeApiVersion() AS I32 |
| uxjsruntime | JsContractVersion | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjsruntime/uxjsruntime.bas:5 | FUNCTION JsContractVersion() AS I32 |
| uxjsruntime | JsQuickJsVersion | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjsruntime/uxjsruntime.bas:9 | FUNCTION JsQuickJsVersion() AS STRING |
| uxjsruntime | JsEvalScriptFlag | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjsruntime/uxjsruntime.bas:13 | FUNCTION JsEvalScriptFlag() AS I32 |
| uxjsruntime | JsEvalModuleFlag | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjsruntime/uxjsruntime.bas:17 | FUNCTION JsEvalModuleFlag() AS I32 |
| uxjsruntime | JsEvalDrainJobsFlag | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjsruntime/uxjsruntime.bas:21 | FUNCTION JsEvalDrainJobsFlag() AS I32 |
| uxjsruntime | JsRuntimeCreate | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjsruntime/uxjsruntime.bas:25 | FUNCTION JsRuntimeCreate() AS I32 |
| uxjsruntime | JsRuntimeFree | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjsruntime/uxjsruntime.bas:29 | FUNCTION JsRuntimeFree(runtimeHandle AS I32) AS I32 |
| uxjsruntime | JsRuntimeMemoryLimitMb | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjsruntime/uxjsruntime.bas:33 | FUNCTION JsRuntimeMemoryLimitMb(runtimeHandle AS I32, megabytes AS I32) AS I32 |
| uxjsruntime | JsRuntimeStackLimitKb | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjsruntime/uxjsruntime.bas:37 | FUNCTION JsRuntimeStackLimitKb(runtimeHandle AS I32, kilobytes AS I32) AS I32 |
| uxjsruntime | JsRuntimeTimeLimitMs | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjsruntime/uxjsruntime.bas:41 | FUNCTION JsRuntimeTimeLimitMs(runtimeHandle AS I32, milliseconds AS I32) AS I32 |
| uxjsruntime | JsRuntimeCollectGarbage | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjsruntime/uxjsruntime.bas:45 | FUNCTION JsRuntimeCollectGarbage(runtimeHandle AS I32) AS I32 |
| uxjsruntime | JsContextCreate | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjsruntime/uxjsruntime.bas:49 | FUNCTION JsContextCreate(runtimeHandle AS I32) AS I32 |
| uxjsruntime | JsContextFree | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjsruntime/uxjsruntime.bas:53 | FUNCTION JsContextFree(contextHandle AS I32) AS I32 |
| uxjsruntime | JsInstallNativeHost | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjsruntime/uxjsruntime.bas:57 | FUNCTION JsInstallNativeHost(contextHandle AS I32) AS I32 |
| uxjsruntime | JsBootstrapUxb | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjsruntime/uxjsruntime.bas:61 | FUNCTION JsBootstrapUxb(contextHandle AS I32, corePath AS STRING, providerPath AS STRING) AS I32 |
| uxjsruntime | JsEval | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjsruntime/uxjsruntime.bas:65 | FUNCTION JsEval(contextHandle AS I32, sourceText AS STRING, filename AS STRING, flags AS I32) AS I32 |
| uxjsruntime | JsEvalFile | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjsruntime/uxjsruntime.bas:69 | FUNCTION JsEvalFile(contextHandle AS I32, pathValue AS STRING, flags AS I32) AS I32 |
| uxjsruntime | JsPumpJobs | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjsruntime/uxjsruntime.bas:73 | FUNCTION JsPumpJobs(runtimeHandle AS I32, maxJobs AS I32) AS I32 |
| uxjsruntime | JsCall | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjsruntime/uxjsruntime.bas:77 | FUNCTION JsCall(contextHandle AS I32, functionName AS STRING, argumentsJson AS STRING) AS I32 |
| uxjsruntime | JsCallAwait | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjsruntime/uxjsruntime.bas:81 | FUNCTION JsCallAwait(contextHandle AS I32, functionName AS STRING, argumentsJson AS STRING, maxJobs AS I32) AS I32 |
| uxjsruntime | JsResultJson | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjsruntime/uxjsruntime.bas:85 | FUNCTION JsResultJson(contextHandle AS I32, resultHandle AS I32) AS STRING |
| uxjsruntime | JsResultFree | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjsruntime/uxjsruntime.bas:89 | FUNCTION JsResultFree(contextHandle AS I32, resultHandle AS I32) AS I32 |
| uxjsruntime | JsLastError | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjsruntime/uxjsruntime.bas:93 | FUNCTION JsLastError(contextHandle AS I32) AS STRING |
| uxjsruntime | JsClearError | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxjsruntime/uxjsruntime.bas:97 | FUNCTION JsClearError(contextHandle AS I32) AS I32 |
| uxllama | Create | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxllama/uxllama.bas:11 | FUNCTION Create() AS U64 |
| uxllama | Free | SUB | H | H | H | H | H | H | H | U | libsx/uxllama/uxllama.bas:15 | SUB Free(h AS U64) |
| uxllama | SetCliPath | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxllama/uxllama.bas:19 | FUNCTION SetCliPath(h AS U64, path AS STRING) AS I32 |
| uxllama | SetModelPath | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxllama/uxllama.bas:23 | FUNCTION SetModelPath(h AS U64, path AS STRING) AS I32 |
| uxllama | SetThreads | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxllama/uxllama.bas:27 | FUNCTION SetThreads(h AS U64, n AS I32) AS I32 |
| uxllama | SetContext | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxllama/uxllama.bas:31 | FUNCTION SetContext(h AS U64, n AS I32) AS I32 |
| uxllama | SetPredict | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxllama/uxllama.bas:35 | FUNCTION SetPredict(h AS U64, n AS I32) AS I32 |
| uxllama | SetTemperature | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxllama/uxllama.bas:39 | FUNCTION SetTemperature(h AS U64, t AS F64) AS I32 |
| uxllama | SetTopP | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxllama/uxllama.bas:43 | FUNCTION SetTopP(h AS U64, p AS F64) AS I32 |
| uxllama | SetTopK | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxllama/uxllama.bas:47 | FUNCTION SetTopK(h AS U64, k AS I32) AS I32 |
| uxllama | SetSeed | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxllama/uxllama.bas:51 | FUNCTION SetSeed(h AS U64, seed AS I32) AS I32 |
| uxllama | LowMemoryProfile | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxllama/uxllama.bas:55 | FUNCTION LowMemoryProfile(h AS U64, profile AS I32) AS I32 |
| uxllama | ModelExists | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxllama/uxllama.bas:59 | FUNCTION ModelExists(h AS U64) AS I32 |
| uxllama | Prompt | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxllama/uxllama.bas:63 | FUNCTION Prompt(h AS U64, prompt AS STRING, outBuf AS U64, outBytes AS I32) AS I32 |
| uxllama | PromptFile | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxllama/uxllama.bas:67 | FUNCTION PromptFile(h AS U64, promptFile AS STRING, outBuf AS U64, outBytes AS I32) AS I32 |
| uxllama | LastError | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxllama/uxllama.bas:71 | FUNCTION LastError(h AS U64, outBuf AS U64, outBytes AS I32) AS I32 |
| uxllama | LastCommand | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxllama/uxllama.bas:75 | FUNCTION LastCommand(h AS U64, outBuf AS U64, outBytes AS I32) AS I32 |
| uxllamax | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxllamax/uxllamax.bas:11 | FUNCTION Version() AS I32 |
| uxllamax | Create | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxllamax/uxllamax.bas:15 | FUNCTION Create() AS U64 |
| uxllamax | Free | SUB | H | H | H | H | H | H | H | U | libsx/uxllamax/uxllamax.bas:19 | SUB Free(h AS U64) |
| uxllamax | SetCliPath | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxllamax/uxllamax.bas:23 | FUNCTION SetCliPath(h AS U64, path AS STRING) AS I32 |
| uxllamax | SetModelPath | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxllamax/uxllamax.bas:27 | FUNCTION SetModelPath(h AS U64, path AS STRING) AS I32 |
| uxllamax | SetThreads | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxllamax/uxllamax.bas:31 | FUNCTION SetThreads(h AS U64, value AS I32) AS I32 |
| uxllamax | SetContext | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxllamax/uxllamax.bas:35 | FUNCTION SetContext(h AS U64, value AS I32) AS I32 |
| uxllamax | SetPredict | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxllamax/uxllamax.bas:39 | FUNCTION SetPredict(h AS U64, value AS I32) AS I32 |
| uxllamax | SetTemperature | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxllamax/uxllamax.bas:43 | FUNCTION SetTemperature(h AS U64, value AS F64) AS I32 |
| uxllamax | SetTopP | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxllamax/uxllamax.bas:47 | FUNCTION SetTopP(h AS U64, value AS F64) AS I32 |
| uxllamax | SetTopK | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxllamax/uxllamax.bas:51 | FUNCTION SetTopK(h AS U64, value AS I32) AS I32 |
| uxllamax | SetSeed | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxllamax/uxllamax.bas:55 | FUNCTION SetSeed(h AS U64, value AS I32) AS I32 |
| uxllamax | LowMemoryProfile | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxllamax/uxllamax.bas:59 | FUNCTION LowMemoryProfile(h AS U64, profile AS I32) AS I32 |
| uxllamax | ModelExists | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxllamax/uxllamax.bas:63 | FUNCTION ModelExists(h AS U64) AS I32 |
| uxllamax | Prompt | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxllamax/uxllamax.bas:67 | FUNCTION Prompt(h AS U64, promptText AS STRING, outBuffer AS U64, outBytes AS I32) AS I32 |
| uxllamax | PromptFile | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxllamax/uxllamax.bas:71 | FUNCTION PromptFile(h AS U64, promptPath AS STRING, outBuffer AS U64, outBytes AS I32) AS I32 |
| uxllamax | LastError | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxllamax/uxllamax.bas:75 | FUNCTION LastError(h AS U64, outBuffer AS U64, outBytes AS I32) AS I32 |
| uxllamax | LastCommand | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxllamax/uxllamax.bas:79 | FUNCTION LastCommand(h AS U64, outBuffer AS U64, outBytes AS I32) AS I32 |
| uxlog | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxlog/uxlog.bas:6 | FUNCTION Version() AS STRING |
| uxlog | Open | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxlog/uxlog.bas:10 | FUNCTION Open(path AS STRING,minLevel AS I32,rotateBytes AS U64) AS U64 |
| uxlog | Write | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxlog/uxlog.bas:14 | FUNCTION Write(handle AS U64,level AS I32,message AS STRING) AS I32 |
| uxlog | Trace | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxlog/uxlog.bas:18 | FUNCTION Trace(handle AS U64,message AS STRING) AS I32 |
| uxlog | Debug | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxlog/uxlog.bas:22 | FUNCTION Debug(handle AS U64,message AS STRING) AS I32 |
| uxlog | Info | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxlog/uxlog.bas:26 | FUNCTION Info(handle AS U64,message AS STRING) AS I32 |
| uxlog | Warning | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxlog/uxlog.bas:30 | FUNCTION Warning(handle AS U64,message AS STRING) AS I32 |
| uxlog | Error | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxlog/uxlog.bas:34 | FUNCTION Error(handle AS U64,message AS STRING) AS I32 |
| uxlog | Fatal | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxlog/uxlog.bas:38 | FUNCTION Fatal(handle AS U64,message AS STRING) AS I32 |
| uxlog | SetLevel | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxlog/uxlog.bas:42 | FUNCTION SetLevel(handle AS U64,level AS I32) AS I32 |
| uxlog | Flush | SUB | H | H | H | H | H | H | H | U | libsx/uxlog/uxlog.bas:46 | SUB Flush(handle AS U64) |
| uxlog | Close | SUB | H | H | H | H | H | H | H | U | libsx/uxlog/uxlog.bas:50 | SUB Close(handle AS U64) |
| uxlog | LastError | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxlog/uxlog.bas:54 | FUNCTION LastError() AS STRING |
| uxlogic | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxlogic/uxlogic.bas:2 | FUNCTION Version() AS I32 |
| uxlogic | LastError | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxlogic/uxlogic.bas:5 | FUNCTION LastError() AS STRING |
| uxlogic | LastText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxlogic/uxlogic.bas:8 | FUNCTION LastText() AS STRING |
| uxlogic | LuaLoad | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxlogic/uxlogic.bas:11 | FUNCTION LuaLoad(dllPath AS STRING) AS I32 |
| uxlogic | LuaNew | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxlogic/uxlogic.bas:14 | FUNCTION LuaNew() AS U64 |
| uxlogic | LuaClose | SUB | H | H | H | H | H | H | H | U | libsx/uxlogic/uxlogic.bas:17 | SUB LuaClose(state AS U64) |
| uxlogic | LuaDoString | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxlogic/uxlogic.bas:20 | FUNCTION LuaDoString(state AS U64, code AS STRING) AS I32 |
| uxlogic | LuaDoFile | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxlogic/uxlogic.bas:23 | FUNCTION LuaDoFile(state AS U64, path AS STRING) AS I32 |
| uxlogic | LuaGetNumber | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxlogic/uxlogic.bas:26 | FUNCTION LuaGetNumber(state AS U64, name AS STRING) AS F64 |
| uxlogic | LuaGetString | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxlogic/uxlogic.bas:29 | FUNCTION LuaGetString(state AS U64, name AS STRING) AS STRING |
| uxlogic | LuaSetNumber | SUB | H | H | H | H | H | H | H | U | libsx/uxlogic/uxlogic.bas:32 | SUB LuaSetNumber(state AS U64, name AS STRING, value AS F64) |
| uxlogic | PrologQuery | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxlogic/uxlogic.bas:35 | FUNCTION PrologQuery(scriptPath AS STRING, goal AS STRING) AS I32 |
| uxlogic | PrologQueryWith | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxlogic/uxlogic.bas:38 | FUNCTION PrologQueryWith(swiplPath AS STRING, scriptPath AS STRING, goal AS STRING) AS I32 |
| uxlogic | Triangle | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxlogic/uxlogic.bas:41 | FUNCTION Triangle(x AS F64, a AS F64, b AS F64, c AS F64) AS F64 |
| uxlogic | Trapezoid | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxlogic/uxlogic.bas:44 | FUNCTION Trapezoid(x AS F64, a AS F64, b AS F64, c AS F64, d AS F64) AS F64 |
| uxlogic | FuzzyAnd | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxlogic/uxlogic.bas:47 | FUNCTION FuzzyAnd(a AS F64, b AS F64) AS F64 |
| uxlogic | FuzzyOr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxlogic/uxlogic.bas:50 | FUNCTION FuzzyOr(a AS F64, b AS F64) AS F64 |
| uxlogic | FuzzyNot | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxlogic/uxlogic.bas:53 | FUNCTION FuzzyNot(value AS F64) AS F64 |
| uxlogic | Weighted | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxlogic/uxlogic.bas:56 | FUNCTION Weighted(value1 AS F64, weight1 AS F64, value2 AS F64, weight2 AS F64) AS F64 |
| uxmath | UXMATH_Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:5 | FUNCTION UXMATH_Version() AS I32 |
| uxmath | UXMATH_VecCreate | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:11 | FUNCTION UXMATH_VecCreate(capacity AS I32) AS U64 |
| uxmath | UXMATH_VecFree | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:17 | FUNCTION UXMATH_VecFree(h AS U64) AS I32 |
| uxmath | UXMATH_VecPush | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:22 | FUNCTION UXMATH_VecPush(h AS U64, value AS F64) AS I32 |
| uxmath | UXMATH_VecSet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:28 | FUNCTION UXMATH_VecSet(h AS U64, index AS I32, value AS F64) AS I32 |
| uxmath | UXMATH_VecGet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:34 | FUNCTION UXMATH_VecGet(h AS U64, index AS I32) AS F64 |
| uxmath | UXMATH_VecCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:40 | FUNCTION UXMATH_VecCount(h AS U64) AS I32 |
| uxmath | UXMATH_VecClear | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:46 | FUNCTION UXMATH_VecClear(h AS U64) AS I32 |
| uxmath | UXMATH_VecDataPtr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:52 | FUNCTION UXMATH_VecDataPtr(h AS U64) AS U64 |
| uxmath | UXMATH_PolyEval | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:58 | FUNCTION UXMATH_PolyEval(coeffs AS U64, x AS F64) AS F64 |
| uxmath | UXMATH_PolyDerivativeEval | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:62 | FUNCTION UXMATH_PolyDerivativeEval(coeffs AS U64, x AS F64) AS F64 |
| uxmath | UXMATH_PolyIntegralEval | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:66 | FUNCTION UXMATH_PolyIntegralEval(coeffs AS U64, a AS F64, b AS F64) AS F64 |
| uxmath | UXMATH_PolyDerivativeCoeff | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:70 | FUNCTION UXMATH_PolyDerivativeCoeff(coeffs AS U64, outCoeffs AS U64) AS I32 |
| uxmath | UXMATH_PolyIntegralCoeff | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:74 | FUNCTION UXMATH_PolyIntegralCoeff(coeffs AS U64, outCoeffs AS U64, c0 AS F64) AS I32 |
| uxmath | UXMATH_PolyBisection | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:78 | FUNCTION UXMATH_PolyBisection(coeffs AS U64, a AS F64, b AS F64, maxIter AS I32, tolerance AS F64) AS F64 |
| uxmath | UXMATH_PolyNewton | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:82 | FUNCTION UXMATH_PolyNewton(coeffs AS U64, x0 AS F64, maxIter AS I32, tolerance AS F64) AS F64 |
| uxmath | UXMATH_NumericDerivativePoly | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:86 | FUNCTION UXMATH_NumericDerivativePoly(coeffs AS U64, x AS F64, h AS F64) AS F64 |
| uxmath | UXMATH_IntegratePolySimpson | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:90 | FUNCTION UXMATH_IntegratePolySimpson(coeffs AS U64, a AS F64, b AS F64, intervals AS I32) AS F64 |
| uxmath | UXMATH_ODE_RK4_Logistic | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:94 | FUNCTION UXMATH_ODE_RK4_Logistic(y0 AS F64, rate AS F64, capacity AS F64, t0 AS F64, t1 AS F64, steps AS I32) AS F64 |
| uxmath | UXMATH_ODE_Euler_Logistic | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:98 | FUNCTION UXMATH_ODE_Euler_Logistic(y0 AS F64, rate AS F64, capacity AS F64, t0 AS F64, t1 AS F64, steps AS I32) AS F64 |
| uxmath | UXMATH_Sigmoid | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:102 | FUNCTION UXMATH_Sigmoid(x AS F64) AS F64 |
| uxmath | UXMATH_DSigmoidFromOutput | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:106 | FUNCTION UXMATH_DSigmoidFromOutput(y AS F64) AS F64 |
| uxmath | UXMATH_ReLU | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:110 | FUNCTION UXMATH_ReLU(x AS F64) AS F64 |
| uxmath | UXMATH_DReLU | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:114 | FUNCTION UXMATH_DReLU(x AS F64) AS F64 |
| uxmath | UXMATH_Tanh | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:118 | FUNCTION UXMATH_Tanh(x AS F64) AS F64 |
| uxmath | UXMATH_DTanhFromOutput | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:122 | FUNCTION UXMATH_DTanhFromOutput(y AS F64) AS F64 |
| uxmath | UXMATH_VecSoftmax | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:126 | FUNCTION UXMATH_VecSoftmax(src AS U64, dst AS U64) AS I32 |
| uxmath | UXMATH_MatCreate | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:130 | FUNCTION UXMATH_MatCreate(rows AS I32, cols AS I32) AS U64 |
| uxmath | UXMATH_MatFree | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:134 | FUNCTION UXMATH_MatFree(matrix AS U64) AS I32 |
| uxmath | UXMATH_MatRows | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:139 | FUNCTION UXMATH_MatRows(matrix AS U64) AS I32 |
| uxmath | UXMATH_MatCols | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:143 | FUNCTION UXMATH_MatCols(matrix AS U64) AS I32 |
| uxmath | UXMATH_MatSet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:147 | FUNCTION UXMATH_MatSet(matrix AS U64, row AS I32, col AS I32, value AS F64) AS I32 |
| uxmath | UXMATH_MatGet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:151 | FUNCTION UXMATH_MatGet(matrix AS U64, row AS I32, col AS I32) AS F64 |
| uxmath | UXMATH_MatFill | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:155 | FUNCTION UXMATH_MatFill(matrix AS U64, value AS F64) AS I32 |
| uxmath | UXMATH_MatRandomUniform | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:159 | FUNCTION UXMATH_MatRandomUniform(matrix AS U64, lo AS F64, hi AS F64, seed AS U32) AS I32 |
| uxmath | UXMATH_MatAdd | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:163 | FUNCTION UXMATH_MatAdd(a AS U64, b AS U64, output AS U64) AS I32 |
| uxmath | UXMATH_MatSub | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:167 | FUNCTION UXMATH_MatSub(a AS U64, b AS U64, output AS U64) AS I32 |
| uxmath | UXMATH_MatMul | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:171 | FUNCTION UXMATH_MatMul(a AS U64, b AS U64, output AS U64) AS I32 |
| uxmath | UXMATH_MatTranspose | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:175 | FUNCTION UXMATH_MatTranspose(a AS U64, output AS U64) AS I32 |
| uxmath | UXMATH_MatApplySigmoid | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:179 | FUNCTION UXMATH_MatApplySigmoid(a AS U64, output AS U64) AS I32 |
| uxmath | UXMATH_MatApplyReLU | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:183 | FUNCTION UXMATH_MatApplyReLU(a AS U64, output AS U64) AS I32 |
| uxmath | UXMATH_MatVecMul | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmath/uxmath.bas:187 | FUNCTION UXMATH_MatVecMul(matrix AS U64, vector AS U64, output AS U64) AS I32 |
| uxmathcore | UXMC_TYPE_I8 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:7 | FUNCTION UXMC_TYPE_I8() AS I32 |
| uxmathcore | UXMC_TYPE_U8 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:10 | FUNCTION UXMC_TYPE_U8() AS I32 |
| uxmathcore | UXMC_TYPE_I16 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:13 | FUNCTION UXMC_TYPE_I16() AS I32 |
| uxmathcore | UXMC_TYPE_U16 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:16 | FUNCTION UXMC_TYPE_U16() AS I32 |
| uxmathcore | UXMC_TYPE_I32 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:19 | FUNCTION UXMC_TYPE_I32() AS I32 |
| uxmathcore | UXMC_TYPE_U32 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:22 | FUNCTION UXMC_TYPE_U32() AS I32 |
| uxmathcore | UXMC_TYPE_I64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:25 | FUNCTION UXMC_TYPE_I64() AS I32 |
| uxmathcore | UXMC_TYPE_U64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:28 | FUNCTION UXMC_TYPE_U64() AS I32 |
| uxmathcore | UXMC_TYPE_F32 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:31 | FUNCTION UXMC_TYPE_F32() AS I32 |
| uxmathcore | UXMC_TYPE_F64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:34 | FUNCTION UXMC_TYPE_F64() AS I32 |
| uxmathcore | UXMC_Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:38 | FUNCTION UXMC_Version() AS I32 |
| uxmathcore | UXMC_TypeSize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:44 | FUNCTION UXMC_TypeSize(typeId AS I32) AS I32 |
| uxmathcore | UXMC_BufferCreate | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:50 | FUNCTION UXMC_BufferCreate(typeId AS I32, count AS I32) AS U64 |
| uxmathcore | UXMC_BufferCreateCapacity | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:56 | FUNCTION UXMC_BufferCreateCapacity(typeId AS I32, count AS I32, capacity AS I32) AS U64 |
| uxmathcore | UXMC_BufferFree | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:62 | FUNCTION UXMC_BufferFree(h AS U64) AS I32 |
| uxmathcore | UXMC_BufferType | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:67 | FUNCTION UXMC_BufferType(h AS U64) AS I32 |
| uxmathcore | UXMC_BufferCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:73 | FUNCTION UXMC_BufferCount(h AS U64) AS I32 |
| uxmathcore | UXMC_BufferCapacity | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:79 | FUNCTION UXMC_BufferCapacity(h AS U64) AS I32 |
| uxmathcore | UXMC_BufferElemSize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:85 | FUNCTION UXMC_BufferElemSize(h AS U64) AS I32 |
| uxmathcore | UXMC_BufferByteSize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:91 | FUNCTION UXMC_BufferByteSize(h AS U64) AS I64 |
| uxmathcore | UXMC_BufferDataPtr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:97 | FUNCTION UXMC_BufferDataPtr(h AS U64) AS U64 |
| uxmathcore | UXMC_BufferClear | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:103 | FUNCTION UXMC_BufferClear(h AS U64) AS I32 |
| uxmathcore | UXMC_BufferResize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:109 | FUNCTION UXMC_BufferResize(h AS U64, count AS I32) AS I32 |
| uxmathcore | UXMC_BufferReserve | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:115 | FUNCTION UXMC_BufferReserve(h AS U64, capacity AS I32) AS I32 |
| uxmathcore | UXMC_BufferFillZero | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:121 | FUNCTION UXMC_BufferFillZero(h AS U64) AS I32 |
| uxmathcore | UXMC_BufferClone | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:127 | FUNCTION UXMC_BufferClone(h AS U64) AS U64 |
| uxmathcore | UXMC_BufferSlice | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:133 | FUNCTION UXMC_BufferSlice(h AS U64, startIndex AS I32, count AS I32) AS U64 |
| uxmathcore | UXMC_BufferAppend | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:139 | FUNCTION UXMC_BufferAppend(dst AS U64, src AS U64) AS I32 |
| uxmathcore | UXMC_BufferCast | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:145 | FUNCTION UXMC_BufferCast(src AS U64, dstType AS I32) AS U64 |
| uxmathcore | UXMC_GetF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:151 | FUNCTION UXMC_GetF64(h AS U64, index AS I32) AS F64 |
| uxmathcore | UXMC_SetF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:158 | FUNCTION UXMC_SetF64(h AS U64, index AS I32, value AS F64) AS I32 |
| uxmathcore | UXMC_PushF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:164 | FUNCTION UXMC_PushF64(h AS U64, value AS F64) AS I32 |
| uxmathcore | UXMC_FillF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:170 | FUNCTION UXMC_FillF64(h AS U64, value AS F64) AS I32 |
| uxmathcore | UXMC_SetI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:176 | FUNCTION UXMC_SetI64(h AS U64, index AS I32, value AS I64) AS I32 |
| uxmathcore | UXMC_PushI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:182 | FUNCTION UXMC_PushI64(h AS U64, value AS I64) AS I32 |
| uxmathcore | UXMC_SetU64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:188 | FUNCTION UXMC_SetU64(h AS U64, index AS I32, value AS U64) AS I32 |
| uxmathcore | UXMC_PushU64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:194 | FUNCTION UXMC_PushU64(h AS U64, value AS U64) AS I32 |
| uxmathcore | UXMC_SetByte | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:200 | FUNCTION UXMC_SetByte(h AS U64, index AS I32, value AS I32) AS I32 |
| uxmathcore | UXMC_PushByte | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:206 | FUNCTION UXMC_PushByte(h AS U64, value AS I32) AS I32 |
| uxmathcore | UXMC_VecAddF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:213 | FUNCTION UXMC_VecAddF64(a AS U64, b AS U64, outv AS U64) AS I32 |
| uxmathcore | UXMC_VecSubF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:219 | FUNCTION UXMC_VecSubF64(a AS U64, b AS U64, outv AS U64) AS I32 |
| uxmathcore | UXMC_VecMulF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:225 | FUNCTION UXMC_VecMulF64(a AS U64, b AS U64, outv AS U64) AS I32 |
| uxmathcore | UXMC_VecDivF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:231 | FUNCTION UXMC_VecDivF64(a AS U64, b AS U64, outv AS U64) AS I32 |
| uxmathcore | UXMC_VecScaleF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:237 | FUNCTION UXMC_VecScaleF64(a AS U64, scalar AS F64, outv AS U64) AS I32 |
| uxmathcore | UXMC_VecAxpyF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:243 | FUNCTION UXMC_VecAxpyF64(alpha AS F64, x AS U64, y AS U64, outv AS U64) AS I32 |
| uxmathcore | UXMC_VecDotF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:249 | FUNCTION UXMC_VecDotF64(a AS U64, b AS U64) AS F64 |
| uxmathcore | UXMC_VecL1NormF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:255 | FUNCTION UXMC_VecL1NormF64(a AS U64) AS F64 |
| uxmathcore | UXMC_VecL2NormF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:261 | FUNCTION UXMC_VecL2NormF64(a AS U64) AS F64 |
| uxmathcore | UXMC_VecNormalizeL2F64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:267 | FUNCTION UXMC_VecNormalizeL2F64(a AS U64, outv AS U64) AS I32 |
| uxmathcore | UXMC_VecMinF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:273 | FUNCTION UXMC_VecMinF64(a AS U64) AS F64 |
| uxmathcore | UXMC_VecMaxF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmathcore/uxmathcore.bas:279 | FUNCTION UXMC_VecMaxF64(a AS U64) AS F64 |
| uxmatrix | RuntimeVersion | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:9 | FUNCTION RuntimeVersion() AS I32 |
| uxmatrix | Create | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:13 | FUNCTION Create(rows AS I32, cols AS I32) AS U64 |
| uxmatrix | Free | SUB | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:17 | SUB Free(m AS U64) |
| uxmatrix | Rows | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:21 | FUNCTION Rows(m AS U64) AS I32 |
| uxmatrix | Cols | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:25 | FUNCTION Cols(m AS U64) AS I32 |
| uxmatrix | Size | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:29 | FUNCTION Size(m AS U64) AS I32 |
| uxmatrix | DataPtr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:33 | FUNCTION DataPtr(m AS U64) AS U64 |
| uxmatrix | Set | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:37 | FUNCTION Set(m AS U64, r AS I32, c AS I32, v AS F64) AS I32 |
| uxmatrix | Get | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:41 | FUNCTION Get(m AS U64, r AS I32, c AS I32) AS F64 |
| uxmatrix | Fill | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:45 | FUNCTION Fill(m AS U64, v AS F64) AS I32 |
| uxmatrix | Zero | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:49 | FUNCTION Zero(m AS U64) AS I32 |
| uxmatrix | Eye | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:53 | FUNCTION Eye(m AS U64) AS I32 |
| uxmatrix | Clone | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:57 | FUNCTION Clone(m AS U64) AS U64 |
| uxmatrix | Transpose | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:61 | FUNCTION Transpose(a AS U64) AS U64 |
| uxmatrix | Add | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:65 | FUNCTION Add(a AS U64, b AS U64) AS U64 |
| uxmatrix | Sub | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:69 | FUNCTION Sub(a AS U64, b AS U64) AS U64 |
| uxmatrix | Scale | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:73 | FUNCTION Scale(a AS U64, s AS F64) AS U64 |
| uxmatrix | Mul | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:77 | FUNCTION Mul(a AS U64, b AS U64) AS U64 |
| uxmatrix | MatVec | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:81 | FUNCTION MatVec(a AS U64, x AS U64) AS U64 |
| uxmatrix | Dot | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:85 | FUNCTION Dot(a AS U64, b AS U64) AS F64 |
| uxmatrix | NormL1 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:89 | FUNCTION NormL1(a AS U64) AS F64 |
| uxmatrix | NormL2 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:93 | FUNCTION NormL2(a AS U64) AS F64 |
| uxmatrix | NormFro | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:97 | FUNCTION NormFro(a AS U64) AS F64 |
| uxmatrix | Trace | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:101 | FUNCTION Trace(a AS U64) AS F64 |
| uxmatrix | PrintMatrix | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:105 | FUNCTION PrintMatrix(a AS U64) AS I32 |
| uxmatrix | Det | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:109 | FUNCTION Det(a AS U64) AS F64 |
| uxmatrix | Solve | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:113 | FUNCTION Solve(a AS U64, b AS U64) AS U64 |
| uxmatrix | Inverse | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:117 | FUNCTION Inverse(a AS U64) AS U64 |
| uxmatrix | Cholesky | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:121 | FUNCTION Cholesky(a AS U64) AS U64 |
| uxmatrix | QR | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:125 | FUNCTION QR(a AS U64, qOutPtr AS U64, rOutPtr AS U64) AS I32 |
| uxmatrix | SVD | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:130 | FUNCTION SVD(a AS U64, uOutPtr AS U64, sOutPtr AS U64, vtOutPtr AS U64) AS I32 |
| uxmatrix | EigenSymmetric | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:135 | FUNCTION EigenSymmetric(a AS U64, valuesOutPtr AS U64, vectorsOutPtr AS U64) AS I32 |
| uxmatrix | RankSVD | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:140 | FUNCTION RankSVD(a AS U64, tol AS F64) AS I32 |
| uxmatrix | Cond2 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxmatrix/uxmatrix.bas:144 | FUNCTION Cond2(a AS U64) AS F64 |
| uxnn | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn/uxnn.bas:24 | FUNCTION Version() AS I32 |
| uxnn | Backend | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn/uxnn.bas:28 | FUNCTION Backend() AS STRING |
| uxnn | Seed | SUB | H | H | H | H | H | H | H | U | libsx/uxnn/uxnn.bas:32 | SUB Seed(seed AS U64) |
| uxnn | NeuronCreate | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn/uxnn.bas:37 | FUNCTION NeuronCreate(inputCount AS I32, activation AS I32) AS U64 |
| uxnn | NeuronFree | SUB | H | H | H | H | H | H | H | U | libsx/uxnn/uxnn.bas:41 | SUB NeuronFree(n AS U64) |
| uxnn | NeuronSetWeight | SUB | H | H | H | H | H | H | H | U | libsx/uxnn/uxnn.bas:45 | SUB NeuronSetWeight(n AS U64, index AS I32, value AS F64) |
| uxnn | NeuronGetWeight | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn/uxnn.bas:49 | FUNCTION NeuronGetWeight(n AS U64, index AS I32) AS F64 |
| uxnn | NeuronSetBias | SUB | H | H | H | H | H | H | H | U | libsx/uxnn/uxnn.bas:53 | SUB NeuronSetBias(n AS U64, value AS F64) |
| uxnn | NeuronGetBias | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn/uxnn.bas:57 | FUNCTION NeuronGetBias(n AS U64) AS F64 |
| uxnn | NeuronForwardPtr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn/uxnn.bas:61 | FUNCTION NeuronForwardPtr(n AS U64, inputPtr AS U64) AS F64 |
| uxnn | DenseLayerCreate | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn/uxnn.bas:66 | FUNCTION DenseLayerCreate(inputDim AS I32, outputDim AS I32, activation AS I32) AS U64 |
| uxnn | ActivationLayerCreate | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn/uxnn.bas:70 | FUNCTION ActivationLayerCreate(size AS I32, activation AS I32) AS U64 |
| uxnn | LayerFree | SUB | H | H | H | H | H | H | H | U | libsx/uxnn/uxnn.bas:74 | SUB LayerFree(layer AS U64) |
| uxnn | LayerInputDim | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn/uxnn.bas:78 | FUNCTION LayerInputDim(layer AS U64) AS I32 |
| uxnn | LayerOutputDim | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn/uxnn.bas:82 | FUNCTION LayerOutputDim(layer AS U64) AS I32 |
| uxnn | LayerSetWeight | SUB | H | H | H | H | H | H | H | U | libsx/uxnn/uxnn.bas:86 | SUB LayerSetWeight(layer AS U64, outIndex AS I32, inIndex AS I32, value AS F64) |
| uxnn | LayerGetWeight | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn/uxnn.bas:90 | FUNCTION LayerGetWeight(layer AS U64, outIndex AS I32, inIndex AS I32) AS F64 |
| uxnn | LayerSetBias | SUB | H | H | H | H | H | H | H | U | libsx/uxnn/uxnn.bas:94 | SUB LayerSetBias(layer AS U64, outIndex AS I32, value AS F64) |
| uxnn | LayerGetBias | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn/uxnn.bas:98 | FUNCTION LayerGetBias(layer AS U64, outIndex AS I32) AS F64 |
| uxnn | LayerInit | SUB | H | H | H | H | H | H | H | U | libsx/uxnn/uxnn.bas:102 | SUB LayerInit(layer AS U64, initKind AS I32, scale AS F64) |
| uxnn | LayerForwardPtr | SUB | H | H | H | H | H | H | H | U | libsx/uxnn/uxnn.bas:106 | SUB LayerForwardPtr(layer AS U64, inputPtr AS U64, outputPtr AS U64) |
| uxnn | NetworkCreate | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn/uxnn.bas:111 | FUNCTION NetworkCreate() AS U64 |
| uxnn | NetworkFree | SUB | H | H | H | H | H | H | H | U | libsx/uxnn/uxnn.bas:115 | SUB NetworkFree(net AS U64) |
| uxnn | NetworkAddLayer | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn/uxnn.bas:119 | FUNCTION NetworkAddLayer(net AS U64, layer AS U64) AS I32 |
| uxnn | NetworkLayerCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn/uxnn.bas:123 | FUNCTION NetworkLayerCount(net AS U64) AS I32 |
| uxnn | NetworkInputDim | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn/uxnn.bas:127 | FUNCTION NetworkInputDim(net AS U64) AS I32 |
| uxnn | NetworkOutputDim | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn/uxnn.bas:131 | FUNCTION NetworkOutputDim(net AS U64) AS I32 |
| uxnn | NetworkForwardPtr | SUB | H | H | H | H | H | H | H | U | libsx/uxnn/uxnn.bas:135 | SUB NetworkForwardPtr(net AS U64, inputPtr AS U64, outputPtr AS U64) |
| uxnn | NetworkPredictArgmaxPtr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn/uxnn.bas:139 | FUNCTION NetworkPredictArgmaxPtr(net AS U64, inputPtr AS U64) AS I32 |
| uxnn | NetworkMSEPtr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn/uxnn.bas:143 | FUNCTION NetworkMSEPtr(net AS U64, xPtr AS U64, yPtr AS U64, sampleCount AS I32, inputDim AS I32, outputDim AS I32) AS F64 |
| uxnn | NetworkTrainMSESGDPtr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn/uxnn.bas:147 | FUNCTION NetworkTrainMSESGDPtr(net AS U64, xPtr AS U64, yPtr AS U64, sampleCount AS I32, inputDim AS I32, outputDim AS I32, epochs AS I32, lr AS F64) AS F64 |
| uxnn | NetworkForwardTensor | SUB | H | H | H | H | H | H | H | U | libsx/uxnn/uxnn.bas:152 | SUB NetworkForwardTensor(net AS U64, inputTensor AS U64, outputTensor AS U64) |
| uxnn | NetworkPredictArgmaxTensor | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn/uxnn.bas:156 | FUNCTION NetworkPredictArgmaxTensor(net AS U64, inputTensor AS U64) AS I32 |
| uxnn2 | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn2/uxnn2.bas:28 | FUNCTION Version() AS I32 |
| uxnn2 | Backend | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn2/uxnn2.bas:32 | FUNCTION Backend() AS STRING |
| uxnn2 | Seed | SUB | H | H | H | H | H | H | H | U | libsx/uxnn2/uxnn2.bas:36 | SUB Seed(seed AS U64) |
| uxnn2 | NetworkCreate | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn2/uxnn2.bas:40 | FUNCTION NetworkCreate(inputDim AS I32) AS U64 |
| uxnn2 | NetworkFree | SUB | H | H | H | H | H | H | H | U | libsx/uxnn2/uxnn2.bas:44 | SUB NetworkFree(net AS U64) |
| uxnn2 | AddDense | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn2/uxnn2.bas:48 | FUNCTION AddDense(net AS U64, outputDim AS I32, activation AS I32) AS I32 |
| uxnn2 | LayerCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn2/uxnn2.bas:52 | FUNCTION LayerCount(net AS U64) AS I32 |
| uxnn2 | InputDim | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn2/uxnn2.bas:56 | FUNCTION InputDim(net AS U64) AS I32 |
| uxnn2 | OutputDim | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn2/uxnn2.bas:60 | FUNCTION OutputDim(net AS U64) AS I32 |
| uxnn2 | Init | SUB | H | H | H | H | H | H | H | U | libsx/uxnn2/uxnn2.bas:64 | SUB Init(net AS U64, initKind AS I32, scale AS F64) |
| uxnn2 | SetOptimizer | SUB | H | H | H | H | H | H | H | U | libsx/uxnn2/uxnn2.bas:68 | SUB SetOptimizer(net AS U64, optKind AS I32, learningRate AS F64) |
| uxnn2 | SetOptimizerParams | SUB | H | H | H | H | H | H | H | U | libsx/uxnn2/uxnn2.bas:72 | SUB SetOptimizerParams(net AS U64, beta1 AS F64, beta2 AS F64, epsilon AS F64, weightDecay AS F64) |
| uxnn2 | ForwardPtr | SUB | H | H | H | H | H | H | H | U | libsx/uxnn2/uxnn2.bas:76 | SUB ForwardPtr(net AS U64, inputPtr AS U64, outputPtr AS U64) |
| uxnn2 | LossMSEPtr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn2/uxnn2.bas:80 | FUNCTION LossMSEPtr(net AS U64, inputPtr AS U64, targetPtr AS U64) AS F64 |
| uxnn2 | TrainSampleMSEPtr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn2/uxnn2.bas:84 | FUNCTION TrainSampleMSEPtr(net AS U64, inputPtr AS U64, targetPtr AS U64) AS F64 |
| uxnn2 | TrainArrayMSEPtr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn2/uxnn2.bas:88 | FUNCTION TrainArrayMSEPtr(net AS U64, xPtr AS U64, yPtr AS U64, sampleCount AS I32, epochs AS I32, shuffle AS I32) AS F64 |
| uxnn2 | PredictArgmaxPtr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn2/uxnn2.bas:92 | FUNCTION PredictArgmaxPtr(net AS U64, inputPtr AS U64) AS I32 |
| uxnn2 | GetWeight | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn2/uxnn2.bas:96 | FUNCTION GetWeight(net AS U64, layerIndex AS I32, outIndex AS I32, inIndex AS I32) AS F64 |
| uxnn2 | SetWeight | SUB | H | H | H | H | H | H | H | U | libsx/uxnn2/uxnn2.bas:100 | SUB SetWeight(net AS U64, layerIndex AS I32, outIndex AS I32, inIndex AS I32, value AS F64) |
| uxnn2 | GetBias | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn2/uxnn2.bas:104 | FUNCTION GetBias(net AS U64, layerIndex AS I32, outIndex AS I32) AS F64 |
| uxnn2 | SetBias | SUB | H | H | H | H | H | H | H | U | libsx/uxnn2/uxnn2.bas:108 | SUB SetBias(net AS U64, layerIndex AS I32, outIndex AS I32, value AS F64) |
| uxnn2 | Save | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn2/uxnn2.bas:112 | FUNCTION Save(net AS U64, path AS STRING) AS I32 |
| uxnn2 | Load | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn2/uxnn2.bas:116 | FUNCTION Load(path AS STRING) AS U64 |
| uxnn3 | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn3/uxnn3.bas:17 | FUNCTION Version() AS I32 |
| uxnn3 | LastError | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn3/uxnn3.bas:21 | FUNCTION LastError() AS STRING |
| uxnn3 | DatasetCreate | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn3/uxnn3.bas:25 | FUNCTION DatasetCreate(rows AS I32, inputDim AS I32, outputDim AS I32) AS U64 |
| uxnn3 | DatasetFree | SUB | H | H | H | H | H | H | H | U | libsx/uxnn3/uxnn3.bas:29 | SUB DatasetFree(ds AS U64) |
| uxnn3 | LoadCSV | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn3/uxnn3.bas:33 | FUNCTION LoadCSV(path AS STRING, inputDim AS I32, outputDim AS I32, hasHeader AS I32) AS U64 |
| uxnn3 | SaveCSV | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn3/uxnn3.bas:37 | FUNCTION SaveCSV(ds AS U64, path AS STRING, includeHeader AS I32) AS I32 |
| uxnn3 | Rows | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn3/uxnn3.bas:41 | FUNCTION Rows(ds AS U64) AS I32 |
| uxnn3 | InputDim | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn3/uxnn3.bas:45 | FUNCTION InputDim(ds AS U64) AS I32 |
| uxnn3 | OutputDim | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn3/uxnn3.bas:49 | FUNCTION OutputDim(ds AS U64) AS I32 |
| uxnn3 | XGet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn3/uxnn3.bas:53 | FUNCTION XGet(ds AS U64, row AS I32, col AS I32) AS F64 |
| uxnn3 | YGet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn3/uxnn3.bas:57 | FUNCTION YGet(ds AS U64, row AS I32, col AS I32) AS F64 |
| uxnn3 | XSet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn3/uxnn3.bas:61 | FUNCTION XSet(ds AS U64, row AS I32, col AS I32, v AS F64) AS I32 |
| uxnn3 | YSet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn3/uxnn3.bas:65 | FUNCTION YSet(ds AS U64, row AS I32, col AS I32, v AS F64) AS I32 |
| uxnn3 | XPtr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn3/uxnn3.bas:69 | FUNCTION XPtr(ds AS U64) AS U64 |
| uxnn3 | YPtr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn3/uxnn3.bas:73 | FUNCTION YPtr(ds AS U64) AS U64 |
| uxnn3 | Shuffle | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn3/uxnn3.bas:77 | FUNCTION Shuffle(ds AS U64, seed AS U32) AS I32 |
| uxnn3 | SplitTrain | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn3/uxnn3.bas:81 | FUNCTION SplitTrain(ds AS U64, ratio AS F64, seed AS U32) AS U64 |
| uxnn3 | SplitTest | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn3/uxnn3.bas:85 | FUNCTION SplitTest(ds AS U64, ratio AS F64, seed AS U32) AS U64 |
| uxnn3 | Standardize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn3/uxnn3.bas:89 | FUNCTION Standardize(ds AS U64) AS I32 |
| uxnn3 | MinMax | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn3/uxnn3.bas:93 | FUNCTION MinMax(ds AS U64, a AS F64, b AS F64) AS I32 |
| uxnn3 | ModelCreate | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn3/uxnn3.bas:97 | FUNCTION ModelCreate(inputDim AS I32) AS U64 |
| uxnn3 | ModelFree | SUB | H | H | H | H | H | H | H | U | libsx/uxnn3/uxnn3.bas:101 | SUB ModelFree(model AS U64) |
| uxnn3 | AddDense | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn3/uxnn3.bas:105 | FUNCTION AddDense(model AS U64, outputDim AS I32, activation AS I32) AS I32 |
| uxnn3 | Init | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn3/uxnn3.bas:109 | FUNCTION Init(model AS U64, seed AS U32, scale AS F64) AS I32 |
| uxnn3 | SetOptimizer | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn3/uxnn3.bas:113 | FUNCTION SetOptimizer(model AS U64, opt AS I32, lr AS F64, momentum AS F64) AS I32 |
| uxnn3 | LayerCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn3/uxnn3.bas:117 | FUNCTION LayerCount(model AS U64) AS I32 |
| uxnn3 | ModelOutputDim | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn3/uxnn3.bas:121 | FUNCTION ModelOutputDim(model AS U64) AS I32 |
| uxnn3 | PredictArgMax | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn3/uxnn3.bas:125 | FUNCTION PredictArgMax(model AS U64, ds AS U64, row AS I32) AS I32 |
| uxnn3 | TrainDataset | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn3/uxnn3.bas:129 | FUNCTION TrainDataset(model AS U64, ds AS U64, epochs AS I32, batchSize AS I32, shuffle AS I32, seed AS U32) AS F64 |
| uxnn3 | EvalMSE | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn3/uxnn3.bas:133 | FUNCTION EvalMSE(model AS U64, ds AS U64) AS F64 |
| uxnn3 | EvalBinaryAccuracy | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn3/uxnn3.bas:137 | FUNCTION EvalBinaryAccuracy(model AS U64, ds AS U64, threshold AS F64) AS F64 |
| uxnn3 | Save | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn3/uxnn3.bas:141 | FUNCTION Save(model AS U64, path AS STRING) AS I32 |
| uxnn3 | Load | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxnn3/uxnn3.bas:145 | FUNCTION Load(path AS STRING) AS U64 |
| uxonnx | Init | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx/uxonnx.bas:8 | FUNCTION Init(runtimeDir AS STRING) AS I32 |
| uxonnx | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx/uxonnx.bas:12 | FUNCTION Version() AS STRING |
| uxonnx | LastError | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx/uxonnx.bas:16 | FUNCTION LastError(session AS U64) AS STRING |
| uxonnx | SessionCreate | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx/uxonnx.bas:20 | FUNCTION SessionCreate(modelPath AS STRING, intraThreads AS I32) AS U64 |
| uxonnx | SessionFree | SUB | H | H | H | H | H | H | H | U | libsx/uxonnx/uxonnx.bas:24 | SUB SessionFree(session AS U64) |
| uxonnx | InputCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx/uxonnx.bas:28 | FUNCTION InputCount(session AS U64) AS I64 |
| uxonnx | OutputCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx/uxonnx.bas:32 | FUNCTION OutputCount(session AS U64) AS I64 |
| uxonnx | InputName | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx/uxonnx.bas:36 | FUNCTION InputName(session AS U64, index AS I64) AS STRING |
| uxonnx | OutputName | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx/uxonnx.bas:40 | FUNCTION OutputName(session AS U64, index AS I64) AS STRING |
| uxonnx | TensorCreate1D | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx/uxonnx.bas:44 | FUNCTION TensorCreate1D(n AS I64) AS U64 |
| uxonnx | TensorCreate2D | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx/uxonnx.bas:48 | FUNCTION TensorCreate2D(r AS I64, c AS I64) AS U64 |
| uxonnx | TensorCreate3D | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx/uxonnx.bas:52 | FUNCTION TensorCreate3D(a AS I64, b AS I64, c AS I64) AS U64 |
| uxonnx | TensorCreate4D | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx/uxonnx.bas:56 | FUNCTION TensorCreate4D(a AS I64, b AS I64, c AS I64, d AS I64) AS U64 |
| uxonnx | TensorFree | SUB | H | H | H | H | H | H | H | U | libsx/uxonnx/uxonnx.bas:60 | SUB TensorFree(t AS U64) |
| uxonnx | TensorCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx/uxonnx.bas:64 | FUNCTION TensorCount(t AS U64) AS I64 |
| uxonnx | TensorRank | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx/uxonnx.bas:68 | FUNCTION TensorRank(t AS U64) AS I64 |
| uxonnx | TensorDim | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx/uxonnx.bas:72 | FUNCTION TensorDim(t AS U64, axis AS I64) AS I64 |
| uxonnx | TensorDataPtr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx/uxonnx.bas:76 | FUNCTION TensorDataPtr(t AS U64) AS U64 |
| uxonnx | TensorSet | SUB | H | H | H | H | H | H | H | U | libsx/uxonnx/uxonnx.bas:80 | SUB TensorSet(t AS U64, idx AS I64, value AS F64) |
| uxonnx | TensorGet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx/uxonnx.bas:84 | FUNCTION TensorGet(t AS U64, idx AS I64) AS F64 |
| uxonnx | Run1 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx/uxonnx.bas:88 | FUNCTION Run1(session AS U64, inputName AS STRING, inputTensor AS U64, outputName AS STRING) AS U64 |
| uxonnx2 | Init | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:24 | FUNCTION Init(runtimeDir AS STRING) AS I32 |
| uxonnx2 | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:28 | FUNCTION Version() AS STRING |
| uxonnx2 | LastError | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:32 | FUNCTION LastError() AS STRING |
| uxonnx2 | ProviderAvailable | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:36 | FUNCTION ProviderAvailable(provider AS I32) AS I32 |
| uxonnx2 | SessionCreate | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:40 | FUNCTION SessionCreate(modelPath AS STRING) AS U64 |
| uxonnx2 | SessionCreateAdvanced | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:44 | FUNCTION SessionCreateAdvanced(modelPath AS STRING, provider AS I32, intraThreads AS I32, interThreads AS I32, graphOpt AS I32) AS U64 |
| uxonnx2 | SessionFree | SUB | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:48 | SUB SessionFree(s AS U64) |
| uxonnx2 | InputCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:52 | FUNCTION InputCount(s AS U64) AS I64 |
| uxonnx2 | OutputCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:56 | FUNCTION OutputCount(s AS U64) AS I64 |
| uxonnx2 | InputName | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:60 | FUNCTION InputName(s AS U64, idx AS I64) AS STRING |
| uxonnx2 | OutputName | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:64 | FUNCTION OutputName(s AS U64, idx AS I64) AS STRING |
| uxonnx2 | InputDType | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:68 | FUNCTION InputDType(s AS U64, idx AS I64) AS I32 |
| uxonnx2 | OutputDType | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:72 | FUNCTION OutputDType(s AS U64, idx AS I64) AS I32 |
| uxonnx2 | InputRank | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:76 | FUNCTION InputRank(s AS U64, idx AS I64) AS I64 |
| uxonnx2 | OutputRank | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:80 | FUNCTION OutputRank(s AS U64, idx AS I64) AS I64 |
| uxonnx2 | InputDim | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:84 | FUNCTION InputDim(s AS U64, idx AS I64, axis AS I64) AS I64 |
| uxonnx2 | OutputDim | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:88 | FUNCTION OutputDim(s AS U64, idx AS I64, axis AS I64) AS I64 |
| uxonnx2 | TensorCreate1D | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:92 | FUNCTION TensorCreate1D(dtype AS I32, n AS I64) AS U64 |
| uxonnx2 | TensorCreate2D | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:96 | FUNCTION TensorCreate2D(dtype AS I32, r AS I64, c AS I64) AS U64 |
| uxonnx2 | TensorCreate3D | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:100 | FUNCTION TensorCreate3D(dtype AS I32, a AS I64, b AS I64, c AS I64) AS U64 |
| uxonnx2 | TensorCreate4D | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:104 | FUNCTION TensorCreate4D(dtype AS I32, a AS I64, b AS I64, c AS I64, d AS I64) AS U64 |
| uxonnx2 | TensorFree | SUB | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:108 | SUB TensorFree(t AS U64) |
| uxonnx2 | TensorDType | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:112 | FUNCTION TensorDType(t AS U64) AS I32 |
| uxonnx2 | TensorRank | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:116 | FUNCTION TensorRank(t AS U64) AS I64 |
| uxonnx2 | TensorDim | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:120 | FUNCTION TensorDim(t AS U64, axis AS I64) AS I64 |
| uxonnx2 | TensorCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:124 | FUNCTION TensorCount(t AS U64) AS I64 |
| uxonnx2 | TensorDataPtr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:128 | FUNCTION TensorDataPtr(t AS U64) AS U64 |
| uxonnx2 | TensorSetF64 | SUB | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:132 | SUB TensorSetF64(t AS U64, idx AS I64, value AS F64) |
| uxonnx2 | TensorGetF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:136 | FUNCTION TensorGetF64(t AS U64, idx AS I64) AS F64 |
| uxonnx2 | TensorSetI64 | SUB | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:140 | SUB TensorSetI64(t AS U64, idx AS I64, value AS I64) |
| uxonnx2 | TensorGetI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:144 | FUNCTION TensorGetI64(t AS U64, idx AS I64) AS I64 |
| uxonnx2 | TensorSetString | SUB | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:148 | SUB TensorSetString(t AS U64, idx AS I64, value AS STRING) |
| uxonnx2 | TensorGetString | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:152 | FUNCTION TensorGetString(t AS U64, idx AS I64) AS STRING |
| uxonnx2 | RunCreate | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:156 | FUNCTION RunCreate(s AS U64) AS U64 |
| uxonnx2 | RunFree | SUB | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:160 | SUB RunFree(r AS U64) |
| uxonnx2 | RunAddInput | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:164 | FUNCTION RunAddInput(r AS U64, name AS STRING, t AS U64) AS I32 |
| uxonnx2 | RunAddOutput | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:168 | FUNCTION RunAddOutput(r AS U64, name AS STRING) AS I32 |
| uxonnx2 | RunExecute | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:172 | FUNCTION RunExecute(r AS U64) AS U64 |
| uxonnx2 | ResultFree | SUB | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:176 | SUB ResultFree(res AS U64) |
| uxonnx2 | ResultCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:180 | FUNCTION ResultCount(res AS U64) AS I64 |
| uxonnx2 | ResultTensor | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:184 | FUNCTION ResultTensor(res AS U64, idx AS I64) AS U64 |
| uxonnx2 | Run1 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxonnx2/uxonnx2.bas:188 | FUNCTION Run1(s AS U64, inputName AS STRING, inputTensor AS U64, outputName AS STRING) AS U64 |
| uxpath | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpath/uxpath.bas:6 | FUNCTION Version() AS STRING |
| uxpath | Join | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpath/uxpath.bas:10 | FUNCTION Join(a AS STRING,b AS STRING) AS STRING |
| uxpath | Combine3 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpath/uxpath.bas:14 | FUNCTION Combine3(a AS STRING,b AS STRING,c AS STRING) AS STRING |
| uxpath | Full | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpath/uxpath.bas:18 | FUNCTION Full(path AS STRING) AS STRING |
| uxpath | Normalize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpath/uxpath.bas:22 | FUNCTION Normalize(path AS STRING) AS STRING |
| uxpath | IsAbsolute | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpath/uxpath.bas:26 | FUNCTION IsAbsolute(path AS STRING) AS I32 |
| uxpath | FileName | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpath/uxpath.bas:30 | FUNCTION FileName(path AS STRING) AS STRING |
| uxpath | DirectoryName | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpath/uxpath.bas:34 | FUNCTION DirectoryName(path AS STRING) AS STRING |
| uxpath | Extension | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpath/uxpath.bas:38 | FUNCTION Extension(path AS STRING) AS STRING |
| uxpath | Stem | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpath/uxpath.bas:42 | FUNCTION Stem(path AS STRING) AS STRING |
| uxpath | ChangeExtension | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpath/uxpath.bas:46 | FUNCTION ChangeExtension(path AS STRING,ext AS STRING) AS STRING |
| uxpath | HasExtension | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpath/uxpath.bas:50 | FUNCTION HasExtension(path AS STRING,ext AS STRING) AS I32 |
| uxpath | IsInside | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpath/uxpath.bas:54 | FUNCTION IsInside(rootPath AS STRING,childPath AS STRING) AS I32 |
| uxpath | ErrorText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpath/uxpath.bas:58 | FUNCTION ErrorText() AS STRING |
| uxprocess | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxprocess/uxprocess.bas:6 | FUNCTION Version() AS STRING |
| uxprocess | Start | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxprocess/uxprocess.bas:10 | FUNCTION Start(command AS STRING,cwd AS STRING,hidden AS I32) AS U64 |
| uxprocess | Wait | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxprocess/uxprocess.bas:14 | FUNCTION Wait(handle AS U64,timeoutMs AS U32) AS I32 |
| uxprocess | IsRunning | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxprocess/uxprocess.bas:18 | FUNCTION IsRunning(handle AS U64) AS I32 |
| uxprocess | ExitCode | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxprocess/uxprocess.bas:22 | FUNCTION ExitCode(handle AS U64) AS I32 |
| uxprocess | ProcessId | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxprocess/uxprocess.bas:26 | FUNCTION ProcessId(handle AS U64) AS U32 |
| uxprocess | Kill | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxprocess/uxprocess.bas:30 | FUNCTION Kill(handle AS U64,exitCode AS U32) AS I32 |
| uxprocess | Close | SUB | H | H | H | H | H | H | H | U | libsx/uxprocess/uxprocess.bas:34 | SUB Close(handle AS U64) |
| uxprocess | ShellOpen | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxprocess/uxprocess.bas:38 | FUNCTION ShellOpen(target AS STRING,parameters AS STRING,cwd AS STRING,showCommand AS I32) AS I32 |
| uxprocess | RunWait | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxprocess/uxprocess.bas:42 | FUNCTION RunWait(command AS STRING,cwd AS STRING,hidden AS I32,timeoutMs AS U32) AS I32 |
| uxprocess | CurrentProcessId | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxprocess/uxprocess.bas:46 | FUNCTION CurrentProcessId() AS U32 |
| uxprocess | ErrorText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxprocess/uxprocess.bas:50 | FUNCTION ErrorText() AS STRING |
| uxpython | PythonVersion | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpython/uxpython.bas:1 | FUNCTION PythonVersion() AS I32 |
| uxpython | PythonFlagIsolated | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpython/uxpython.bas:5 | FUNCTION PythonFlagIsolated() AS I32 |
| uxpython | PythonFlagIgnoreEnvironment | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpython/uxpython.bas:9 | FUNCTION PythonFlagIgnoreEnvironment() AS I32 |
| uxpython | PythonFlagNoSite | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpython/uxpython.bas:13 | FUNCTION PythonFlagNoSite() AS I32 |
| uxpython | PythonOpen | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpython/uxpython.bas:17 | FUNCTION PythonOpen(pythonHome AS STRING, venvPath AS STRING, modulePath AS STRING, flags AS I32) AS U64 |
| uxpython | PythonClose | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpython/uxpython.bas:21 | FUNCTION PythonClose(session AS U64) AS I32 |
| uxpython | PythonReady | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpython/uxpython.bas:25 | FUNCTION PythonReady(session AS U64) AS I32 |
| uxpython | PythonAddPath | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpython/uxpython.bas:29 | FUNCTION PythonAddPath(session AS U64, pathValue AS STRING) AS I32 |
| uxpython | PythonError | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpython/uxpython.bas:33 | FUNCTION PythonError(session AS U64) AS STRING |
| uxpython | PythonRuntimeVersion | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpython/uxpython.bas:37 | FUNCTION PythonRuntimeVersion(session AS U64) AS STRING |
| uxpython | PythonImport | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpython/uxpython.bas:41 | FUNCTION PythonImport(session AS U64, moduleName AS STRING) AS U64 |
| uxpython | PythonGet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpython/uxpython.bas:45 | FUNCTION PythonGet(session AS U64, objectHandle AS U64, attributeName AS STRING) AS U64 |
| uxpython | PythonCall | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpython/uxpython.bas:49 | FUNCTION PythonCall(session AS U64, callableHandle AS U64, argsJson AS STRING, kwargsJson AS STRING) AS U64 |
| uxpython | PythonCallModule | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpython/uxpython.bas:53 | FUNCTION PythonCallModule(session AS U64, moduleName AS STRING, functionName AS STRING, argsJson AS STRING, kwargsJson AS STRING) AS U64 |
| uxpython | PythonInt | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpython/uxpython.bas:57 | FUNCTION PythonInt(session AS U64, objectHandle AS U64) AS I64 |
| uxpython | PythonFloat | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpython/uxpython.bas:61 | FUNCTION PythonFloat(session AS U64, objectHandle AS U64) AS F64 |
| uxpython | PythonString | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpython/uxpython.bas:65 | FUNCTION PythonString(session AS U64, objectHandle AS U64) AS STRING |
| uxpython | PythonJson | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpython/uxpython.bas:69 | FUNCTION PythonJson(session AS U64, objectHandle AS U64) AS STRING |
| uxpython | PythonRelease | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpython/uxpython.bas:73 | FUNCTION PythonRelease(session AS U64, objectHandle AS U64) AS I32 |
| uxpython | PythonShutdown | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxpython/uxpython.bas:77 | FUNCTION PythonShutdown() AS I32 |
| uxraylib | AdapterVersion | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:16 | FUNCTION AdapterVersion() AS I32 |
| uxraylib | RaylibVersion | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:19 | FUNCTION RaylibVersion() AS STRING |
| uxraylib | RayguiVersion | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:22 | FUNCTION RayguiVersion() AS STRING |
| uxraylib | RectangleArea | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:25 | FUNCTION RectangleArea(width AS F64, height AS F64) AS F64 |
| uxraylib | ColorRGBA | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:28 | FUNCTION ColorRGBA(r AS I32, g AS I32, b AS I32, a AS I32) AS U32 |
| uxraylib | InitWindow | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:31 | SUB InitWindow(width AS I32, height AS I32, title AS STRING) |
| uxraylib | WindowShouldClose | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:34 | FUNCTION WindowShouldClose() AS I32 |
| uxraylib | WindowReady | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:37 | FUNCTION WindowReady() AS I32 |
| uxraylib | SetTargetFPS | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:40 | SUB SetTargetFPS(fps AS I32) |
| uxraylib | FrameTime | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:43 | FUNCTION FrameTime() AS F64 |
| uxraylib | KeyDown | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:46 | FUNCTION KeyDown(key AS I32) AS I32 |
| uxraylib | KeyPressed | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:49 | FUNCTION KeyPressed(key AS I32) AS I32 |
| uxraylib | BeginDrawing | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:52 | SUB BeginDrawing() |
| uxraylib | EndDrawing | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:55 | SUB EndDrawing() |
| uxraylib | ClearBackground | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:58 | SUB ClearBackground(r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib | DrawText | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:61 | SUB DrawText(text AS STRING, x AS I32, y AS I32, fontSize AS I32, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib | DrawCircle | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:64 | SUB DrawCircle(x AS F64, y AS F64, radius AS F64, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib | DrawRectangle | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:67 | SUB DrawRectangle(x AS F64, y AS F64, width AS F64, height AS F64, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib | CircleCollision | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:70 | FUNCTION CircleCollision(ax AS F64, ay AS F64, ar AS F64, bx AS F64, by AS F64, br AS F64) AS I32 |
| uxraylib | LoadTexture | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:73 | FUNCTION LoadTexture(path AS STRING) AS I32 |
| uxraylib | TextureWidth | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:76 | FUNCTION TextureWidth(handle AS I32) AS I32 |
| uxraylib | TextureHeight | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:79 | FUNCTION TextureHeight(handle AS I32) AS I32 |
| uxraylib | UnloadTexture | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:82 | SUB UnloadTexture(handle AS I32) |
| uxraylib | LoadFont | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:85 | FUNCTION LoadFont(path AS STRING) AS I32 |
| uxraylib | DrawFont | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:88 | SUB DrawFont(handle AS I32, text AS STRING, x AS F64, y AS F64, size AS F64, spacing AS F64, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib | UnloadFont | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:91 | SUB UnloadFont(handle AS I32) |
| uxraylib | SetCameraScroll | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:94 | SUB SetCameraScroll(x AS F64, y AS F64) |
| uxraylib | DrawSprite | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:97 | SUB DrawSprite(handle AS I32, sourceX AS F64, sourceY AS F64, sourceWidth AS F64, sourceHeight AS F64, worldX AS F64, worldY AS F64, scale AS F64, rotation AS F64) |
| uxraylib | RectCollision | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:100 | FUNCTION RectCollision(ax AS F64, ay AS F64, aw AS F64, ah AS F64, bx AS F64, by AS F64, bw AS F64, bh AS F64) AS I32 |
| uxraylib | SpriteFrame | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:103 | FUNCTION SpriteFrame(frame AS I32, frameCount AS I32) AS I32 |
| uxraylib | GuiButton | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:106 | FUNCTION GuiButton(x AS F64, y AS F64, width AS F64, height AS F64, text AS STRING) AS I32 |
| uxraylib | InitAudio | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:109 | SUB InitAudio() |
| uxraylib | AudioReady | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:112 | FUNCTION AudioReady() AS I32 |
| uxraylib | CloseAudio | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:115 | SUB CloseAudio() |
| uxraylib | CloseWindow | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:118 | SUB CloseWindow() |
| uxraylib | IsWindowFullscreen | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:123 | FUNCTION IsWindowFullscreen() AS I32 |
| uxraylib | IsWindowFocused | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:126 | FUNCTION IsWindowFocused() AS I32 |
| uxraylib | IsWindowResized | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:129 | FUNCTION IsWindowResized() AS I32 |
| uxraylib | IsWindowMinimized | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:132 | FUNCTION IsWindowMinimized() AS I32 |
| uxraylib | IsWindowMaximized | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:135 | FUNCTION IsWindowMaximized() AS I32 |
| uxraylib | ToggleFullscreen | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:138 | SUB ToggleFullscreen() |
| uxraylib | SetWindowTitle | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:141 | SUB SetWindowTitle(title AS STRING) |
| uxraylib | SetWindowSize | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:144 | SUB SetWindowSize(width AS I32, height AS I32) |
| uxraylib | SetWindowPosition | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:147 | SUB SetWindowPosition(x AS I32, y AS I32) |
| uxraylib | SetWindowMinSize | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:150 | SUB SetWindowMinSize(width AS I32, height AS I32) |
| uxraylib | GetScreenWidth | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:153 | FUNCTION GetScreenWidth() AS I32 |
| uxraylib | GetScreenHeight | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:156 | FUNCTION GetScreenHeight() AS I32 |
| uxraylib | GetFPS | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:159 | FUNCTION GetFPS() AS I32 |
| uxraylib | GetTime | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:162 | FUNCTION GetTime() AS F64 |
| uxraylib | SetConfigFlags | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:165 | SUB SetConfigFlags(flags AS U32) |
| uxraylib | TakeScreenshot | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:168 | SUB TakeScreenshot(fileName AS STRING) |
| uxraylib | WaitTime | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:171 | SUB WaitTime(seconds AS F64) |
| uxraylib | ShowCursor | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:176 | SUB ShowCursor() |
| uxraylib | HideCursor | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:179 | SUB HideCursor() |
| uxraylib | IsCursorHidden | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:182 | FUNCTION IsCursorHidden() AS I32 |
| uxraylib | EnableCursor | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:185 | SUB EnableCursor() |
| uxraylib | DisableCursor | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:188 | SUB DisableCursor() |
| uxraylib | SetRandomSeed | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:193 | SUB SetRandomSeed(seed AS U32) |
| uxraylib | GetRandomValue | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:196 | FUNCTION GetRandomValue(minVal AS I32, maxVal AS I32) AS I32 |
| uxraylib | KeyReleased | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:201 | FUNCTION KeyReleased(key AS I32) AS I32 |
| uxraylib | KeyUp | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:204 | FUNCTION KeyUp(key AS I32) AS I32 |
| uxraylib | GetKeyPressed | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:207 | FUNCTION GetKeyPressed() AS I32 |
| uxraylib | GetCharPressed | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:210 | FUNCTION GetCharPressed() AS I32 |
| uxraylib | SetExitKey | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:213 | SUB SetExitKey(key AS I32) |
| uxraylib | MouseButtonPressed | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:218 | FUNCTION MouseButtonPressed(button AS I32) AS I32 |
| uxraylib | MouseButtonDown | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:221 | FUNCTION MouseButtonDown(button AS I32) AS I32 |
| uxraylib | MouseButtonReleased | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:224 | FUNCTION MouseButtonReleased(button AS I32) AS I32 |
| uxraylib | MouseButtonUp | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:227 | FUNCTION MouseButtonUp(button AS I32) AS I32 |
| uxraylib | GetMouseX | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:230 | FUNCTION GetMouseX() AS I32 |
| uxraylib | GetMouseY | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:233 | FUNCTION GetMouseY() AS I32 |
| uxraylib | SetMousePosition | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:236 | SUB SetMousePosition(x AS I32, y AS I32) |
| uxraylib | GetMouseWheelMove | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:239 | FUNCTION GetMouseWheelMove() AS F64 |
| uxraylib | DrawPixel | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:244 | SUB DrawPixel(x AS I32, y AS I32, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib | DrawLine | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:247 | SUB DrawLine(x1 AS F64, y1 AS F64, x2 AS F64, y2 AS F64, thick AS F64, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib | DrawCircleLines | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:250 | SUB DrawCircleLines(x AS F64, y AS F64, radius AS F64, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib | DrawCircleGradient | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:254 | SUB DrawCircleGradient(x AS F64, y AS F64, radius AS F64, color1 AS U32, color2 AS U32) |
| uxraylib | DrawEllipse | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:257 | SUB DrawEllipse(x AS F64, y AS F64, radiusH AS F64, radiusV AS F64, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib | DrawEllipseLines | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:260 | SUB DrawEllipseLines(x AS F64, y AS F64, radiusH AS F64, radiusV AS F64, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib | DrawRectangleLines | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:263 | SUB DrawRectangleLines(x AS F64, y AS F64, width AS F64, height AS F64, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib | DrawRectangleRounded | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:266 | SUB DrawRectangleRounded(x AS F64, y AS F64, width AS F64, height AS F64, roundness AS F64, segments AS I32, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib | DrawRectangleGradientV | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:270 | SUB DrawRectangleGradientV(x AS F64, y AS F64, width AS F64, height AS F64, color1 AS U32, color2 AS U32) |
| uxraylib | DrawRectangleGradientH | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:273 | SUB DrawRectangleGradientH(x AS F64, y AS F64, width AS F64, height AS F64, color1 AS U32, color2 AS U32) |
| uxraylib | DrawTriangle | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:276 | SUB DrawTriangle(x1 AS F64, y1 AS F64, x2 AS F64, y2 AS F64, x3 AS F64, y3 AS F64, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib | DrawTriangleLines | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:279 | SUB DrawTriangleLines(x1 AS F64, y1 AS F64, x2 AS F64, y2 AS F64, x3 AS F64, y3 AS F64, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib | DrawPoly | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:282 | SUB DrawPoly(x AS F64, y AS F64, sides AS I32, radius AS F64, rotation AS F64, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib | DrawPolyLines | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:285 | SUB DrawPolyLines(x AS F64, y AS F64, sides AS I32, radius AS F64, rotation AS F64, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib | CollisionCircleRec | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:290 | FUNCTION CollisionCircleRec(cx AS F64, cy AS F64, radius AS F64, rx AS F64, ry AS F64, rw AS F64, rh AS F64) AS I32 |
| uxraylib | CollisionPointRec | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:293 | FUNCTION CollisionPointRec(px AS F64, py AS F64, rx AS F64, ry AS F64, rw AS F64, rh AS F64) AS I32 |
| uxraylib | CollisionPointCircle | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:296 | FUNCTION CollisionPointCircle(px AS F64, py AS F64, cx AS F64, cy AS F64, radius AS F64) AS I32 |
| uxraylib | CollisionPointTriangle | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:299 | FUNCTION CollisionPointTriangle(px AS F64, py AS F64, x1 AS F64, y1 AS F64, x2 AS F64, y2 AS F64, x3 AS F64, y3 AS F64) AS I32 |
| uxraylib | MeasureText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:304 | FUNCTION MeasureText(text AS STRING, fontSize AS I32) AS I32 |
| uxraylib | DrawFPS | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:307 | SUB DrawFPS(x AS I32, y AS I32) |
| uxraylib | TextureValid | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:312 | FUNCTION TextureValid(handle AS I32) AS I32 |
| uxraylib | DrawTexture | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:315 | SUB DrawTexture(handle AS I32, x AS F64, y AS F64, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib | DrawTextureEx | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:318 | SUB DrawTextureEx(handle AS I32, x AS F64, y AS F64, rotation AS F64, scale AS F64, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib | LoadSound | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:323 | FUNCTION LoadSound(path AS STRING) AS I32 |
| uxraylib | PlaySound | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:326 | SUB PlaySound(handle AS I32) |
| uxraylib | StopSound | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:329 | SUB StopSound(handle AS I32) |
| uxraylib | PauseSound | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:332 | SUB PauseSound(handle AS I32) |
| uxraylib | ResumeSound | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:335 | SUB ResumeSound(handle AS I32) |
| uxraylib | SoundPlaying | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:338 | FUNCTION SoundPlaying(handle AS I32) AS I32 |
| uxraylib | SetSoundVolume | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:341 | SUB SetSoundVolume(handle AS I32, volume AS F64) |
| uxraylib | SetSoundPitch | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:344 | SUB SetSoundPitch(handle AS I32, pitch AS F64) |
| uxraylib | UnloadSound | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:347 | SUB UnloadSound(handle AS I32) |
| uxraylib | LoadMusicStream | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:352 | FUNCTION LoadMusicStream(path AS STRING) AS I32 |
| uxraylib | PlayMusicStream | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:355 | SUB PlayMusicStream(handle AS I32) |
| uxraylib | UpdateMusicStream | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:358 | SUB UpdateMusicStream(handle AS I32) |
| uxraylib | StopMusicStream | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:361 | SUB StopMusicStream(handle AS I32) |
| uxraylib | PauseMusicStream | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:364 | SUB PauseMusicStream(handle AS I32) |
| uxraylib | ResumeMusicStream | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:367 | SUB ResumeMusicStream(handle AS I32) |
| uxraylib | MusicStreamPlaying | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:370 | FUNCTION MusicStreamPlaying(handle AS I32) AS I32 |
| uxraylib | SetMusicVolume | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:373 | SUB SetMusicVolume(handle AS I32, volume AS F64) |
| uxraylib | GetMusicTimePlayed | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:376 | FUNCTION GetMusicTimePlayed(handle AS I32) AS F64 |
| uxraylib | GetMusicTimeLength | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:379 | FUNCTION GetMusicTimeLength(handle AS I32) AS F64 |
| uxraylib | UnloadMusicStream | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:382 | SUB UnloadMusicStream(handle AS I32) |
| uxraylib | SetMasterVolume | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:385 | SUB SetMasterVolume(volume AS F64) |
| uxraylib | LoadRenderTexture | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:390 | FUNCTION LoadRenderTexture(width AS I32, height AS I32) AS I32 |
| uxraylib | RenderTextureValid | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:393 | FUNCTION RenderTextureValid(handle AS I32) AS I32 |
| uxraylib | UnloadRenderTexture | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:396 | SUB UnloadRenderTexture(handle AS I32) |
| uxraylib | BeginTextureMode | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:399 | SUB BeginTextureMode(handle AS I32) |
| uxraylib | EndTextureMode | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:402 | SUB EndTextureMode() |
| uxraylib | DrawRenderTexture | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:405 | SUB DrawRenderTexture(handle AS I32, x AS F64, y AS F64, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib | TextureSetFilter | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:410 | SUB TextureSetFilter(handle AS I32, filter AS I32) |
| uxraylib | TextureSetWrap | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:413 | SUB TextureSetWrap(handle AS I32, wrap AS I32) |
| uxraylib | TextureGenMipmaps | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:416 | SUB TextureGenMipmaps(handle AS I32) |
| uxraylib | DrawTextureRec | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:420 | SUB DrawTextureRec(handle AS I32, srcX AS F64, srcY AS F64, srcW AS F64, srcH AS F64, x AS F64, y AS F64, rgba AS U32) |
| uxraylib | DrawTexturePro | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:425 | SUB DrawTexturePro(handle AS I32, srcX AS F64, srcY AS F64, srcW AS F64, srcH AS F64, dstX AS F64, dstY AS F64, scale AS F64, rotation AS F64, rgba AS U32) |
| uxraylib | ColorFade | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:430 | FUNCTION ColorFade(rgba AS U32, alpha AS F64) AS U32 |
| uxraylib | ColorAlpha | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:433 | FUNCTION ColorAlpha(rgba AS U32, alpha AS F64) AS U32 |
| uxraylib | ColorBrightness | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:436 | FUNCTION ColorBrightness(rgba AS U32, factor AS F64) AS U32 |
| uxraylib | ColorContrast | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:439 | FUNCTION ColorContrast(rgba AS U32, contrast AS F64) AS U32 |
| uxraylib | ColorLerp | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:442 | FUNCTION ColorLerp(color1 AS U32, color2 AS U32, factor AS F64) AS U32 |
| uxraylib | ColorIsEqual | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:445 | FUNCTION ColorIsEqual(color1 AS U32, color2 AS U32) AS I32 |
| uxraylib | GetColor | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:448 | FUNCTION GetColor(hexValue AS U32) AS U32 |
| uxraylib | FileExists | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:453 | FUNCTION FileExists(fileName AS STRING) AS I32 |
| uxraylib | DirectoryExists | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:456 | FUNCTION DirectoryExists(dirPath AS STRING) AS I32 |
| uxraylib | GetFileExtension | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:459 | FUNCTION GetFileExtension(fileName AS STRING) AS STRING |
| uxraylib | GetFileNameOnly | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:462 | FUNCTION GetFileNameOnly(filePath AS STRING) AS STRING |
| uxraylib | GetWorkingDirectory | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:465 | FUNCTION GetWorkingDirectory() AS STRING |
| uxraylib | SetTextLineSpacing | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:470 | SUB SetTextLineSpacing(spacing AS I32) |
| uxraylib | BeginMode2D | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:475 | SUB BeginMode2D(offsetX AS F64, offsetY AS F64, targetX AS F64, targetY AS F64, rotation AS F64, zoom AS F64) |
| uxraylib | EndMode2D | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:478 | SUB EndMode2D() |
| uxraylib | DrawRing | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:484 | SUB DrawRing(x AS F64, y AS F64, innerRadius AS F64, outerRadius AS F64, startAngle AS F64, endAngle AS F64, segments AS I32, rgba AS U32) |
| uxraylib | DrawLineBezier | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:487 | SUB DrawLineBezier(x1 AS F64, y1 AS F64, x2 AS F64, y2 AS F64, thick AS F64, rgba AS U32) |
| uxraylib | ImageGenColor | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:493 | FUNCTION ImageGenColor(width AS I32, height AS I32, rgba AS U32) AS I32 |
| uxraylib | ImageGenChecked | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:496 | FUNCTION ImageGenChecked(width AS I32, height AS I32, checksX AS I32, checksY AS I32, color1 AS U32, color2 AS U32) AS I32 |
| uxraylib | ImageGenGradientLinear | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:499 | FUNCTION ImageGenGradientLinear(width AS I32, height AS I32, direction AS I32, startColor AS U32, endColor AS U32) AS I32 |
| uxraylib | ImageLoad | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:502 | FUNCTION ImageLoad(path AS STRING) AS I32 |
| uxraylib | ImageCopy | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:505 | FUNCTION ImageCopy(image AS I32) AS I32 |
| uxraylib | ImageUnload | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:508 | SUB ImageUnload(image AS I32) |
| uxraylib | ImageValid | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:511 | FUNCTION ImageValid(image AS I32) AS I32 |
| uxraylib | ImageWidth | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:514 | FUNCTION ImageWidth(image AS I32) AS I32 |
| uxraylib | ImageHeight | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:517 | FUNCTION ImageHeight(image AS I32) AS I32 |
| uxraylib | ImagePixelFormat | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:520 | FUNCTION ImagePixelFormat(image AS I32) AS I32 |
| uxraylib | ImageGetColor | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:523 | FUNCTION ImageGetColor(image AS I32, x AS I32, y AS I32) AS U32 |
| uxraylib | ImageClearBackground | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:526 | SUB ImageClearBackground(image AS I32, rgba AS U32) |
| uxraylib | ImageDrawPixel | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:529 | SUB ImageDrawPixel(image AS I32, x AS I32, y AS I32, rgba AS U32) |
| uxraylib | ImageDrawLine | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:532 | SUB ImageDrawLine(image AS I32, x1 AS I32, y1 AS I32, x2 AS I32, y2 AS I32, rgba AS U32) |
| uxraylib | ImageDrawCircle | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:535 | SUB ImageDrawCircle(image AS I32, centerX AS I32, centerY AS I32, radius AS I32, rgba AS U32) |
| uxraylib | ImageDrawRectangle | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:538 | SUB ImageDrawRectangle(image AS I32, x AS I32, y AS I32, width AS I32, height AS I32, rgba AS U32) |
| uxraylib | ImageResize | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:541 | SUB ImageResize(image AS I32, width AS I32, height AS I32) |
| uxraylib | ImageResizeNN | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:544 | SUB ImageResizeNN(image AS I32, width AS I32, height AS I32) |
| uxraylib | ImageCrop | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:547 | SUB ImageCrop(image AS I32, x AS I32, y AS I32, width AS I32, height AS I32) |
| uxraylib | ImageFlipVertical | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:550 | SUB ImageFlipVertical(image AS I32) |
| uxraylib | ImageFlipHorizontal | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:553 | SUB ImageFlipHorizontal(image AS I32) |
| uxraylib | ImageRotateCW | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:556 | SUB ImageRotateCW(image AS I32) |
| uxraylib | ImageRotateCCW | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:559 | SUB ImageRotateCCW(image AS I32) |
| uxraylib | ImageColorInvert | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:562 | SUB ImageColorInvert(image AS I32) |
| uxraylib | ImageColorGrayscale | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:565 | SUB ImageColorGrayscale(image AS I32) |
| uxraylib | ImageColorContrast | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:568 | SUB ImageColorContrast(image AS I32, contrast AS F64) |
| uxraylib | ImageColorBrightness | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:571 | SUB ImageColorBrightness(image AS I32, brightness AS I32) |
| uxraylib | ImageColorTint | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:574 | SUB ImageColorTint(image AS I32, rgba AS U32) |
| uxraylib | ImageConvertFormat | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:577 | SUB ImageConvertFormat(image AS I32, newFormat AS I32) |
| uxraylib | ImageExport | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:580 | FUNCTION ImageExport(image AS I32, path AS STRING) AS I32 |
| uxraylib | GuiLabel | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib.bas:585 | SUB GuiLabel(x AS F64, y AS F64, width AS F64, height AS F64, text AS STRING) |
| uxraylib | CheckCollisionSpheres | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_3d_cpu.bas:8 | FUNCTION CheckCollisionSpheres(c1x AS F64, c1y AS F64, c1z AS F64, r1 AS F64, c2x AS F64, c2y AS F64, c2z AS F64, r2 AS F64) AS I32 |
| uxraylib | CheckCollisionBoxesSlots | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_3d_cpu.bas:11 | FUNCTION CheckCollisionBoxesSlots(min1 AS I32, max1 AS I32, min2 AS I32, max2 AS I32) AS I32 |
| uxraylib | CheckCollisionBoxSphereSlots | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_3d_cpu.bas:14 | FUNCTION CheckCollisionBoxSphereSlots(minSlot AS I32, maxSlot AS I32, cx AS F64, cy AS F64, cz AS F64, radius AS F64) AS I32 |
| uxraylib | RayCollisionSphereSlots | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_3d_cpu.bas:17 | FUNCTION RayCollisionSphereSlots(posSlot AS I32, dirSlot AS I32, cx AS F64, cy AS F64, cz AS F64, radius AS F64) AS I32 |
| uxraylib | RayCollisionBoxSlots | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_3d_cpu.bas:20 | FUNCTION RayCollisionBoxSlots(posSlot AS I32, dirSlot AS I32, minSlot AS I32, maxSlot AS I32) AS I32 |
| uxraylib | RayCollisionTriangleSlots | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_3d_cpu.bas:23 | FUNCTION RayCollisionTriangleSlots(posSlot AS I32, dirSlot AS I32, p1 AS I32, p2 AS I32, p3 AS I32) AS I32 |
| uxraylib | RayCollisionQuadSlots | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_3d_cpu.bas:26 | FUNCTION RayCollisionQuadSlots(posSlot AS I32, dirSlot AS I32, p1 AS I32, p2 AS I32, p3 AS I32, p4 AS I32) AS I32 |
| uxraylib | RayHit | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_3d_cpu.bas:29 | FUNCTION RayHit() AS I32 |
| uxraylib | RayDistance | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_3d_cpu.bas:32 | FUNCTION RayDistance() AS F64 |
| uxraylib | RayPoint | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_3d_cpu.bas:36 | FUNCTION RayPoint(component AS I32) AS F64 |
| uxraylib | RayNormal | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_3d_cpu.bas:39 | FUNCTION RayNormal(component AS I32) AS F64 |
| uxraylib | CameraCreate | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_3d_cpu.bas:43 | FUNCTION CameraCreate(posSlot AS I32, targetSlot AS I32, upSlot AS I32, fovy AS F64, projection AS I32) AS I32 |
| uxraylib | CameraRelease | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_3d_cpu.bas:46 | SUB CameraRelease(handle AS I32) |
| uxraylib | CameraValid | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_3d_cpu.bas:49 | FUNCTION CameraValid(handle AS I32) AS I32 |
| uxraylib | CameraGet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_3d_cpu.bas:53 | FUNCTION CameraGet(handle AS I32, part AS I32, component AS I32) AS F64 |
| uxraylib | CameraSet | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_3d_cpu.bas:56 | SUB CameraSet(handle AS I32, part AS I32, x AS F64, y AS F64, z AS F64) |
| uxraylib | CameraUpdatePro | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_3d_cpu.bas:60 | SUB CameraUpdatePro(handle AS I32, moveForward AS F64, moveRight AS F64, moveUp AS F64, yaw AS F64, pitch AS F64, roll AS F64, zoom AS F64) |
| uxraylib | CameraMatrix | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_3d_cpu.bas:64 | FUNCTION CameraMatrix(handle AS I32) AS I32 |
| uxraylib | WorldToScreen | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_3d_cpu.bas:68 | SUB WorldToScreen(handle AS I32, px AS F64, py AS F64, pz AS F64, width AS I32, height AS I32) |
| uxraylib | ScreenToWorldRay | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_3d_cpu.bas:72 | SUB ScreenToWorldRay(handle AS I32, sx AS F64, sy AS F64, width AS I32, height AS I32) |
| uxraylib | Clamp | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:6 | FUNCTION Clamp(value AS F64, minValue AS F64, maxValue AS F64) AS F64 |
| uxraylib | Lerp | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:9 | FUNCTION Lerp(begin AS F64, finish AS F64, amount AS F64) AS F64 |
| uxraylib | Normalize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:12 | FUNCTION Normalize(value AS F64, begin AS F64, finish AS F64) AS F64 |
| uxraylib | Remap | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:15 | FUNCTION Remap(value AS F64, inputStart AS F64, inputEnd AS F64, outputStart AS F64, outputEnd AS F64) AS F64 |
| uxraylib | Wrap | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:18 | FUNCTION Wrap(value AS F64, minValue AS F64, maxValue AS F64) AS F64 |
| uxraylib | FloatEquals | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:21 | FUNCTION FloatEquals(x AS F64, y AS F64) AS I32 |
| uxraylib | Vector2Zero | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:24 | SUB Vector2Zero() |
| uxraylib | Vector2One | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:27 | SUB Vector2One() |
| uxraylib | Vector2Add | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:30 | SUB Vector2Add(v1x AS F64, v1y AS F64, v2x AS F64, v2y AS F64) |
| uxraylib | Vector2AddValue | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:33 | SUB Vector2AddValue(vx AS F64, vy AS F64, addend AS F64) |
| uxraylib | Vector2Subtract | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:36 | SUB Vector2Subtract(v1x AS F64, v1y AS F64, v2x AS F64, v2y AS F64) |
| uxraylib | Vector2SubtractValue | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:39 | SUB Vector2SubtractValue(vx AS F64, vy AS F64, amount AS F64) |
| uxraylib | Vector2Length | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:42 | FUNCTION Vector2Length(vx AS F64, vy AS F64) AS F64 |
| uxraylib | Vector2LengthSqr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:45 | FUNCTION Vector2LengthSqr(vx AS F64, vy AS F64) AS F64 |
| uxraylib | Vector2DotProduct | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:48 | FUNCTION Vector2DotProduct(v1x AS F64, v1y AS F64, v2x AS F64, v2y AS F64) AS F64 |
| uxraylib | Vector2Distance | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:51 | FUNCTION Vector2Distance(v1x AS F64, v1y AS F64, v2x AS F64, v2y AS F64) AS F64 |
| uxraylib | Vector2DistanceSqr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:54 | FUNCTION Vector2DistanceSqr(v1x AS F64, v1y AS F64, v2x AS F64, v2y AS F64) AS F64 |
| uxraylib | Vector2Angle | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:57 | FUNCTION Vector2Angle(v1x AS F64, v1y AS F64, v2x AS F64, v2y AS F64) AS F64 |
| uxraylib | Vector2LineAngle | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:60 | FUNCTION Vector2LineAngle(beginx AS F64, beginy AS F64, finishx AS F64, finishy AS F64) AS F64 |
| uxraylib | Vector2Scale | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:63 | SUB Vector2Scale(vx AS F64, vy AS F64, scale AS F64) |
| uxraylib | Vector2Multiply | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:66 | SUB Vector2Multiply(v1x AS F64, v1y AS F64, v2x AS F64, v2y AS F64) |
| uxraylib | Vector2Negate | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:69 | SUB Vector2Negate(vx AS F64, vy AS F64) |
| uxraylib | Vector2Divide | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:72 | SUB Vector2Divide(v1x AS F64, v1y AS F64, v2x AS F64, v2y AS F64) |
| uxraylib | Vector2Normalize | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:75 | SUB Vector2Normalize(vx AS F64, vy AS F64) |
| uxraylib | Vector2Transform | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:78 | SUB Vector2Transform(vx AS F64, vy AS F64, matrix AS I32) |
| uxraylib | Vector2Lerp | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:81 | SUB Vector2Lerp(v1x AS F64, v1y AS F64, v2x AS F64, v2y AS F64, amount AS F64) |
| uxraylib | Vector2Reflect | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:84 | SUB Vector2Reflect(vx AS F64, vy AS F64, normalx AS F64, normaly AS F64) |
| uxraylib | Vector2Min | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:87 | SUB Vector2Min(v1x AS F64, v1y AS F64, v2x AS F64, v2y AS F64) |
| uxraylib | Vector2Max | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:90 | SUB Vector2Max(v1x AS F64, v1y AS F64, v2x AS F64, v2y AS F64) |
| uxraylib | Vector2Rotate | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:93 | SUB Vector2Rotate(vx AS F64, vy AS F64, angle AS F64) |
| uxraylib | Vector2MoveTowards | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:96 | SUB Vector2MoveTowards(vx AS F64, vy AS F64, targetx AS F64, targety AS F64, maxDistance AS F64) |
| uxraylib | Vector2Invert | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:99 | SUB Vector2Invert(vx AS F64, vy AS F64) |
| uxraylib | Vector2Clamp | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:102 | SUB Vector2Clamp(vx AS F64, vy AS F64, minValuex AS F64, minValuey AS F64, maxValuex AS F64, maxValuey AS F64) |
| uxraylib | Vector2ClampValue | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:105 | SUB Vector2ClampValue(vx AS F64, vy AS F64, minValue AS F64, maxValue AS F64) |
| uxraylib | Vector2Equals | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:108 | FUNCTION Vector2Equals(px AS F64, py AS F64, qx AS F64, qy AS F64) AS I32 |
| uxraylib | Vector2Refract | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:111 | SUB Vector2Refract(vx AS F64, vy AS F64, nx AS F64, ny AS F64, r AS F64) |
| uxraylib | Vector3Zero | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:114 | SUB Vector3Zero() |
| uxraylib | Vector3One | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:117 | SUB Vector3One() |
| uxraylib | Vector3Add | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:120 | SUB Vector3Add(v1x AS F64, v1y AS F64, v1z AS F64, v2x AS F64, v2y AS F64, v2z AS F64) |
| uxraylib | Vector3AddValue | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:123 | SUB Vector3AddValue(vx AS F64, vy AS F64, vz AS F64, addend AS F64) |
| uxraylib | Vector3Subtract | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:126 | SUB Vector3Subtract(v1x AS F64, v1y AS F64, v1z AS F64, v2x AS F64, v2y AS F64, v2z AS F64) |
| uxraylib | Vector3SubtractValue | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:129 | SUB Vector3SubtractValue(vx AS F64, vy AS F64, vz AS F64, amount AS F64) |
| uxraylib | Vector3Scale | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:132 | SUB Vector3Scale(vx AS F64, vy AS F64, vz AS F64, scalar AS F64) |
| uxraylib | Vector3Multiply | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:135 | SUB Vector3Multiply(v1x AS F64, v1y AS F64, v1z AS F64, v2x AS F64, v2y AS F64, v2z AS F64) |
| uxraylib | Vector3CrossProduct | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:138 | SUB Vector3CrossProduct(v1x AS F64, v1y AS F64, v1z AS F64, v2x AS F64, v2y AS F64, v2z AS F64) |
| uxraylib | Vector3Perpendicular | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:141 | SUB Vector3Perpendicular(vx AS F64, vy AS F64, vz AS F64) |
| uxraylib | Vector3Length | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:144 | FUNCTION Vector3Length(vx AS F64, vy AS F64, vz AS F64) AS F64 |
| uxraylib | Vector3LengthSqr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:147 | FUNCTION Vector3LengthSqr(vx AS F64, vy AS F64, vz AS F64) AS F64 |
| uxraylib | Vector3DotProduct | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:150 | FUNCTION Vector3DotProduct(v1x AS F64, v1y AS F64, v1z AS F64, v2x AS F64, v2y AS F64, v2z AS F64) AS F64 |
| uxraylib | Vector3Distance | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:153 | FUNCTION Vector3Distance(v1x AS F64, v1y AS F64, v1z AS F64, v2x AS F64, v2y AS F64, v2z AS F64) AS F64 |
| uxraylib | Vector3DistanceSqr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:156 | FUNCTION Vector3DistanceSqr(v1x AS F64, v1y AS F64, v1z AS F64, v2x AS F64, v2y AS F64, v2z AS F64) AS F64 |
| uxraylib | Vector3Angle | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:159 | FUNCTION Vector3Angle(v1x AS F64, v1y AS F64, v1z AS F64, v2x AS F64, v2y AS F64, v2z AS F64) AS F64 |
| uxraylib | Vector3Negate | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:162 | SUB Vector3Negate(vx AS F64, vy AS F64, vz AS F64) |
| uxraylib | Vector3Divide | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:165 | SUB Vector3Divide(v1x AS F64, v1y AS F64, v1z AS F64, v2x AS F64, v2y AS F64, v2z AS F64) |
| uxraylib | Vector3Normalize | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:168 | SUB Vector3Normalize(vx AS F64, vy AS F64, vz AS F64) |
| uxraylib | Vector3Project | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:171 | SUB Vector3Project(v1x AS F64, v1y AS F64, v1z AS F64, v2x AS F64, v2y AS F64, v2z AS F64) |
| uxraylib | Vector3Reject | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:174 | SUB Vector3Reject(v1x AS F64, v1y AS F64, v1z AS F64, v2x AS F64, v2y AS F64, v2z AS F64) |
| uxraylib | Vector3Transform | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:177 | SUB Vector3Transform(vx AS F64, vy AS F64, vz AS F64, matrix AS I32) |
| uxraylib | Vector3RotateByQuaternion | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:180 | SUB Vector3RotateByQuaternion(vx AS F64, vy AS F64, vz AS F64, qx AS F64, qy AS F64, qz AS F64, qw AS F64) |
| uxraylib | Vector3RotateByAxisAngle | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:183 | SUB Vector3RotateByAxisAngle(vx AS F64, vy AS F64, vz AS F64, axisx AS F64, axisy AS F64, axisz AS F64, angle AS F64) |
| uxraylib | Vector3MoveTowards | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:186 | SUB Vector3MoveTowards(vx AS F64, vy AS F64, vz AS F64, targetx AS F64, targety AS F64, targetz AS F64, maxDistance AS F64) |
| uxraylib | Vector3Lerp | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:189 | SUB Vector3Lerp(v1x AS F64, v1y AS F64, v1z AS F64, v2x AS F64, v2y AS F64, v2z AS F64, amount AS F64) |
| uxraylib | Vector3Reflect | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:192 | SUB Vector3Reflect(vx AS F64, vy AS F64, vz AS F64, normalx AS F64, normaly AS F64, normalz AS F64) |
| uxraylib | Vector3Min | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:195 | SUB Vector3Min(v1x AS F64, v1y AS F64, v1z AS F64, v2x AS F64, v2y AS F64, v2z AS F64) |
| uxraylib | Vector3Max | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:198 | SUB Vector3Max(v1x AS F64, v1y AS F64, v1z AS F64, v2x AS F64, v2y AS F64, v2z AS F64) |
| uxraylib | Vector3Unproject | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:201 | SUB Vector3Unproject(sourcex AS F64, sourcey AS F64, sourcez AS F64, projection AS I32, view AS I32) |
| uxraylib | Vector3Invert | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:204 | SUB Vector3Invert(vx AS F64, vy AS F64, vz AS F64) |
| uxraylib | Vector3Clamp | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:207 | SUB Vector3Clamp(vx AS F64, vy AS F64, vz AS F64, minValuex AS F64, minValuey AS F64, minValuez AS F64, maxValuex AS F64, maxValuey AS F64, maxValuez AS F64) |
| uxraylib | Vector3ClampValue | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:210 | SUB Vector3ClampValue(vx AS F64, vy AS F64, vz AS F64, minValue AS F64, maxValue AS F64) |
| uxraylib | Vector3Equals | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:213 | FUNCTION Vector3Equals(px AS F64, py AS F64, pz AS F64, qx AS F64, qy AS F64, qz AS F64) AS I32 |
| uxraylib | Vector3Refract | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:216 | SUB Vector3Refract(vx AS F64, vy AS F64, vz AS F64, nx AS F64, ny AS F64, nz AS F64, r AS F64) |
| uxraylib | Vector4Zero | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:219 | SUB Vector4Zero() |
| uxraylib | Vector4One | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:222 | SUB Vector4One() |
| uxraylib | Vector4Add | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:225 | SUB Vector4Add(v1x AS F64, v1y AS F64, v1z AS F64, v1w AS F64, v2x AS F64, v2y AS F64, v2z AS F64, v2w AS F64) |
| uxraylib | Vector4AddValue | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:228 | SUB Vector4AddValue(vx AS F64, vy AS F64, vz AS F64, vw AS F64, addend AS F64) |
| uxraylib | Vector4Subtract | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:231 | SUB Vector4Subtract(v1x AS F64, v1y AS F64, v1z AS F64, v1w AS F64, v2x AS F64, v2y AS F64, v2z AS F64, v2w AS F64) |
| uxraylib | Vector4SubtractValue | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:234 | SUB Vector4SubtractValue(vx AS F64, vy AS F64, vz AS F64, vw AS F64, addend AS F64) |
| uxraylib | Vector4Length | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:237 | FUNCTION Vector4Length(vx AS F64, vy AS F64, vz AS F64, vw AS F64) AS F64 |
| uxraylib | Vector4LengthSqr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:240 | FUNCTION Vector4LengthSqr(vx AS F64, vy AS F64, vz AS F64, vw AS F64) AS F64 |
| uxraylib | Vector4DotProduct | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:243 | FUNCTION Vector4DotProduct(v1x AS F64, v1y AS F64, v1z AS F64, v1w AS F64, v2x AS F64, v2y AS F64, v2z AS F64, v2w AS F64) AS F64 |
| uxraylib | Vector4Distance | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:246 | FUNCTION Vector4Distance(v1x AS F64, v1y AS F64, v1z AS F64, v1w AS F64, v2x AS F64, v2y AS F64, v2z AS F64, v2w AS F64) AS F64 |
| uxraylib | Vector4DistanceSqr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:249 | FUNCTION Vector4DistanceSqr(v1x AS F64, v1y AS F64, v1z AS F64, v1w AS F64, v2x AS F64, v2y AS F64, v2z AS F64, v2w AS F64) AS F64 |
| uxraylib | Vector4Scale | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:252 | SUB Vector4Scale(vx AS F64, vy AS F64, vz AS F64, vw AS F64, scale AS F64) |
| uxraylib | Vector4Multiply | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:255 | SUB Vector4Multiply(v1x AS F64, v1y AS F64, v1z AS F64, v1w AS F64, v2x AS F64, v2y AS F64, v2z AS F64, v2w AS F64) |
| uxraylib | Vector4Negate | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:258 | SUB Vector4Negate(vx AS F64, vy AS F64, vz AS F64, vw AS F64) |
| uxraylib | Vector4Divide | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:261 | SUB Vector4Divide(v1x AS F64, v1y AS F64, v1z AS F64, v1w AS F64, v2x AS F64, v2y AS F64, v2z AS F64, v2w AS F64) |
| uxraylib | Vector4Normalize | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:264 | SUB Vector4Normalize(vx AS F64, vy AS F64, vz AS F64, vw AS F64) |
| uxraylib | Vector4Min | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:267 | SUB Vector4Min(v1x AS F64, v1y AS F64, v1z AS F64, v1w AS F64, v2x AS F64, v2y AS F64, v2z AS F64, v2w AS F64) |
| uxraylib | Vector4Max | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:270 | SUB Vector4Max(v1x AS F64, v1y AS F64, v1z AS F64, v1w AS F64, v2x AS F64, v2y AS F64, v2z AS F64, v2w AS F64) |
| uxraylib | Vector4Lerp | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:273 | SUB Vector4Lerp(v1x AS F64, v1y AS F64, v1z AS F64, v1w AS F64, v2x AS F64, v2y AS F64, v2z AS F64, v2w AS F64, amount AS F64) |
| uxraylib | Vector4MoveTowards | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:276 | SUB Vector4MoveTowards(vx AS F64, vy AS F64, vz AS F64, vw AS F64, targetx AS F64, targety AS F64, targetz AS F64, targetw AS F64, maxDistance AS F64) |
| uxraylib | Vector4Invert | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:279 | SUB Vector4Invert(vx AS F64, vy AS F64, vz AS F64, vw AS F64) |
| uxraylib | Vector4Equals | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:282 | FUNCTION Vector4Equals(px AS F64, py AS F64, pz AS F64, pw AS F64, qx AS F64, qy AS F64, qz AS F64, qw AS F64) AS I32 |
| uxraylib | MatrixDeterminant | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:285 | FUNCTION MatrixDeterminant(matrix AS I32) AS F64 |
| uxraylib | MatrixTrace | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:288 | FUNCTION MatrixTrace(matrix AS I32) AS F64 |
| uxraylib | MatrixTranspose | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:291 | FUNCTION MatrixTranspose(matrix AS I32) AS I32 |
| uxraylib | MatrixInvert | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:294 | FUNCTION MatrixInvert(matrix AS I32) AS I32 |
| uxraylib | MatrixIdentity | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:297 | FUNCTION MatrixIdentity() AS I32 |
| uxraylib | MatrixAdd | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:300 | FUNCTION MatrixAdd(leftEdge AS I32, rightEdge AS I32) AS I32 |
| uxraylib | MatrixSubtract | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:303 | FUNCTION MatrixSubtract(leftEdge AS I32, rightEdge AS I32) AS I32 |
| uxraylib | MatrixMultiply | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:306 | FUNCTION MatrixMultiply(leftEdge AS I32, rightEdge AS I32) AS I32 |
| uxraylib | MatrixTranslate | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:309 | FUNCTION MatrixTranslate(x AS F64, y AS F64, z AS F64) AS I32 |
| uxraylib | MatrixRotate | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:312 | FUNCTION MatrixRotate(axisx AS F64, axisy AS F64, axisz AS F64, angle AS F64) AS I32 |
| uxraylib | MatrixRotateX | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:315 | FUNCTION MatrixRotateX(angle AS F64) AS I32 |
| uxraylib | MatrixRotateY | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:318 | FUNCTION MatrixRotateY(angle AS F64) AS I32 |
| uxraylib | MatrixRotateZ | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:321 | FUNCTION MatrixRotateZ(angle AS F64) AS I32 |
| uxraylib | MatrixRotateXYZ | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:324 | FUNCTION MatrixRotateXYZ(anglex AS F64, angley AS F64, anglez AS F64) AS I32 |
| uxraylib | MatrixRotateZYX | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:327 | FUNCTION MatrixRotateZYX(anglex AS F64, angley AS F64, anglez AS F64) AS I32 |
| uxraylib | MatrixScale | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:330 | FUNCTION MatrixScale(x AS F64, y AS F64, z AS F64) AS I32 |
| uxraylib | MatrixFrustum | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:333 | FUNCTION MatrixFrustum(leftEdge AS F64, rightEdge AS F64, bottomEdge AS F64, topEdge AS F64, nearPlane AS F64, farPlane AS F64) AS I32 |
| uxraylib | MatrixPerspective | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:336 | FUNCTION MatrixPerspective(fovY AS F64, aspect AS F64, nearPlane AS F64, farPlane AS F64) AS I32 |
| uxraylib | MatrixOrtho | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:339 | FUNCTION MatrixOrtho(leftEdge AS F64, rightEdge AS F64, bottomEdge AS F64, topEdge AS F64, nearPlane AS F64, farPlane AS F64) AS I32 |
| uxraylib | MatrixLookAt | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:342 | FUNCTION MatrixLookAt(eyex AS F64, eyey AS F64, eyez AS F64, targetx AS F64, targety AS F64, targetz AS F64, upx AS F64, upy AS F64, upz AS F64) AS I32 |
| uxraylib | QuaternionAdd | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:345 | SUB QuaternionAdd(q1x AS F64, q1y AS F64, q1z AS F64, q1w AS F64, q2x AS F64, q2y AS F64, q2z AS F64, q2w AS F64) |
| uxraylib | QuaternionAddValue | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:348 | SUB QuaternionAddValue(qx AS F64, qy AS F64, qz AS F64, qw AS F64, addend AS F64) |
| uxraylib | QuaternionSubtract | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:351 | SUB QuaternionSubtract(q1x AS F64, q1y AS F64, q1z AS F64, q1w AS F64, q2x AS F64, q2y AS F64, q2z AS F64, q2w AS F64) |
| uxraylib | QuaternionSubtractValue | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:354 | SUB QuaternionSubtractValue(qx AS F64, qy AS F64, qz AS F64, qw AS F64, amount AS F64) |
| uxraylib | QuaternionIdentity | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:357 | SUB QuaternionIdentity() |
| uxraylib | QuaternionLength | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:360 | FUNCTION QuaternionLength(qx AS F64, qy AS F64, qz AS F64, qw AS F64) AS F64 |
| uxraylib | QuaternionNormalize | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:363 | SUB QuaternionNormalize(qx AS F64, qy AS F64, qz AS F64, qw AS F64) |
| uxraylib | QuaternionInvert | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:366 | SUB QuaternionInvert(qx AS F64, qy AS F64, qz AS F64, qw AS F64) |
| uxraylib | QuaternionMultiply | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:369 | SUB QuaternionMultiply(q1x AS F64, q1y AS F64, q1z AS F64, q1w AS F64, q2x AS F64, q2y AS F64, q2z AS F64, q2w AS F64) |
| uxraylib | QuaternionScale | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:372 | SUB QuaternionScale(qx AS F64, qy AS F64, qz AS F64, qw AS F64, factor AS F64) |
| uxraylib | QuaternionDivide | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:375 | SUB QuaternionDivide(q1x AS F64, q1y AS F64, q1z AS F64, q1w AS F64, q2x AS F64, q2y AS F64, q2z AS F64, q2w AS F64) |
| uxraylib | QuaternionLerp | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:378 | SUB QuaternionLerp(q1x AS F64, q1y AS F64, q1z AS F64, q1w AS F64, q2x AS F64, q2y AS F64, q2z AS F64, q2w AS F64, amount AS F64) |
| uxraylib | QuaternionNlerp | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:381 | SUB QuaternionNlerp(q1x AS F64, q1y AS F64, q1z AS F64, q1w AS F64, q2x AS F64, q2y AS F64, q2z AS F64, q2w AS F64, amount AS F64) |
| uxraylib | QuaternionSlerp | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:384 | SUB QuaternionSlerp(q1x AS F64, q1y AS F64, q1z AS F64, q1w AS F64, q2x AS F64, q2y AS F64, q2z AS F64, q2w AS F64, amount AS F64) |
| uxraylib | QuaternionFromVector3ToVector3 | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:387 | SUB QuaternionFromVector3ToVector3(fromVecx AS F64, fromVecy AS F64, fromVecz AS F64, toVecx AS F64, toVecy AS F64, toVecz AS F64) |
| uxraylib | QuaternionFromMatrix | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:390 | SUB QuaternionFromMatrix(matrix AS I32) |
| uxraylib | QuaternionToMatrix | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:393 | FUNCTION QuaternionToMatrix(qx AS F64, qy AS F64, qz AS F64, qw AS F64) AS I32 |
| uxraylib | QuaternionFromAxisAngle | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:396 | SUB QuaternionFromAxisAngle(axisx AS F64, axisy AS F64, axisz AS F64, angle AS F64) |
| uxraylib | QuaternionFromEuler | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:399 | SUB QuaternionFromEuler(pitch AS F64, yaw AS F64, roll AS F64) |
| uxraylib | QuaternionToEuler | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:402 | SUB QuaternionToEuler(qx AS F64, qy AS F64, qz AS F64, qw AS F64) |
| uxraylib | QuaternionTransform | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:405 | SUB QuaternionTransform(qx AS F64, qy AS F64, qz AS F64, qw AS F64, matrix AS I32) |
| uxraylib | QuaternionEquals | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math.bas:408 | FUNCTION QuaternionEquals(px AS F64, py AS F64, pz AS F64, pw AS F64, qx AS F64, qy AS F64, qz AS F64, qw AS F64) AS I32 |
| uxraylib | ResGet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math_core.bas:12 | FUNCTION ResGet(reg AS I32, component AS I32) AS F64 |
| uxraylib | ResX | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math_core.bas:15 | FUNCTION ResX() AS F64 |
| uxraylib | ResY | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math_core.bas:18 | FUNCTION ResY() AS F64 |
| uxraylib | ResZ | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math_core.bas:21 | FUNCTION ResZ() AS F64 |
| uxraylib | ResW | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math_core.bas:24 | FUNCTION ResW() AS F64 |
| uxraylib | VectorSlotSet | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math_core.bas:29 | SUB VectorSlotSet(slotIndex AS I32, x AS F64, y AS F64, z AS F64, w AS F64) |
| uxraylib | MathLastError | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math_core.bas:33 | FUNCTION MathLastError() AS I32 |
| uxraylib | MathClearError | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math_core.bas:36 | SUB MathClearError() |
| uxraylib | MatrixRelease | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math_core.bas:40 | SUB MatrixRelease(handle AS I32) |
| uxraylib | MatrixLiveCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math_core.bas:43 | FUNCTION MatrixLiveCount() AS I32 |
| uxraylib | MatrixCopy | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math_core.bas:46 | FUNCTION MatrixCopy(handle AS I32) AS I32 |
| uxraylib | MatrixElement | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math_core.bas:49 | FUNCTION MatrixElement(handle AS I32, index AS I32) AS F64 |
| uxraylib | MatrixSetElement | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math_core.bas:52 | FUNCTION MatrixSetElement(handle AS I32, index AS I32, value AS F64) AS I32 |
| uxraylib | MatrixAt | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math_core.bas:56 | FUNCTION MatrixAt(handle AS I32, row AS I32, col AS I32) AS F64 |
| uxraylib | Vector3OrthoNormalize | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math_core.bas:61 | SUB Vector3OrthoNormalize(v1x AS F64, v1y AS F64, v1z AS F64, v2x AS F64, v2y AS F64, v2z AS F64) |
| uxraylib | QuaternionToAxisAngle | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math_core.bas:65 | FUNCTION QuaternionToAxisAngle(qx AS F64, qy AS F64, qz AS F64, qw AS F64) AS F64 |
| uxraylib | MatrixDecompose | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math_core.bas:69 | SUB MatrixDecompose(handle AS I32) |
| uxraylib | Vector3CubicHermiteSlots | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math_core.bas:74 | SUB Vector3CubicHermiteSlots(v1Slot AS I32, tangent1Slot AS I32, v2Slot AS I32, tangent2Slot AS I32, amount AS F64) |
| uxraylib | Vector3BarycenterSlots | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math_core.bas:77 | SUB Vector3BarycenterSlots(pSlot AS I32, aSlot AS I32, bSlot AS I32, cSlot AS I32) |
| uxraylib | QuaternionCubicHermiteSplineSlots | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib/uxraylib_math_core.bas:80 | SUB QuaternionCubicHermiteSplineSlots(q1Slot AS I32, outTangent1Slot AS I32, q2Slot AS I32, inTangent2Slot AS I32, t AS F64) |
| uxraylib_s100 | AdapterVersion | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:16 | FUNCTION AdapterVersion() AS I32 |
| uxraylib_s100 | RaylibVersion | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:19 | FUNCTION RaylibVersion() AS STRING |
| uxraylib_s100 | RayguiVersion | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:22 | FUNCTION RayguiVersion() AS STRING |
| uxraylib_s100 | RectangleArea | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:25 | FUNCTION RectangleArea(width AS F64, height AS F64) AS F64 |
| uxraylib_s100 | ColorRGBA | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:28 | FUNCTION ColorRGBA(r AS I32, g AS I32, b AS I32, a AS I32) AS U32 |
| uxraylib_s100 | InitWindow | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:31 | SUB InitWindow(width AS I32, height AS I32, title AS STRING) |
| uxraylib_s100 | WindowShouldClose | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:34 | FUNCTION WindowShouldClose() AS I32 |
| uxraylib_s100 | WindowReady | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:37 | FUNCTION WindowReady() AS I32 |
| uxraylib_s100 | SetTargetFPS | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:40 | SUB SetTargetFPS(fps AS I32) |
| uxraylib_s100 | FrameTime | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:43 | FUNCTION FrameTime() AS F64 |
| uxraylib_s100 | KeyDown | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:46 | FUNCTION KeyDown(key AS I32) AS I32 |
| uxraylib_s100 | KeyPressed | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:49 | FUNCTION KeyPressed(key AS I32) AS I32 |
| uxraylib_s100 | BeginDrawing | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:52 | SUB BeginDrawing() |
| uxraylib_s100 | EndDrawing | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:55 | SUB EndDrawing() |
| uxraylib_s100 | ClearBackground | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:58 | SUB ClearBackground(r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib_s100 | DrawText | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:61 | SUB DrawText(text AS STRING, x AS I32, y AS I32, fontSize AS I32, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib_s100 | DrawCircle | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:64 | SUB DrawCircle(x AS F64, y AS F64, radius AS F64, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib_s100 | DrawRectangle | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:67 | SUB DrawRectangle(x AS F64, y AS F64, width AS F64, height AS F64, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib_s100 | CircleCollision | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:70 | FUNCTION CircleCollision(ax AS F64, ay AS F64, ar AS F64, bx AS F64, by AS F64, br AS F64) AS I32 |
| uxraylib_s100 | LoadTexture | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:73 | FUNCTION LoadTexture(path AS STRING) AS I32 |
| uxraylib_s100 | TextureWidth | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:76 | FUNCTION TextureWidth(handle AS I32) AS I32 |
| uxraylib_s100 | TextureHeight | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:79 | FUNCTION TextureHeight(handle AS I32) AS I32 |
| uxraylib_s100 | UnloadTexture | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:82 | SUB UnloadTexture(handle AS I32) |
| uxraylib_s100 | LoadFont | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:85 | FUNCTION LoadFont(path AS STRING) AS I32 |
| uxraylib_s100 | DrawFont | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:88 | SUB DrawFont(handle AS I32, text AS STRING, x AS F64, y AS F64, size AS F64, spacing AS F64, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib_s100 | UnloadFont | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:91 | SUB UnloadFont(handle AS I32) |
| uxraylib_s100 | SetCameraScroll | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:94 | SUB SetCameraScroll(x AS F64, y AS F64) |
| uxraylib_s100 | DrawSprite | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:97 | SUB DrawSprite(handle AS I32, sourceX AS F64, sourceY AS F64, sourceWidth AS F64, sourceHeight AS F64, worldX AS F64, worldY AS F64, scale AS F64, rotation AS F64) |
| uxraylib_s100 | RectCollision | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:100 | FUNCTION RectCollision(ax AS F64, ay AS F64, aw AS F64, ah AS F64, bx AS F64, by AS F64, bw AS F64, bh AS F64) AS I32 |
| uxraylib_s100 | SpriteFrame | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:103 | FUNCTION SpriteFrame(frame AS I32, frameCount AS I32) AS I32 |
| uxraylib_s100 | GuiButton | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:106 | FUNCTION GuiButton(x AS F64, y AS F64, width AS F64, height AS F64, text AS STRING) AS I32 |
| uxraylib_s100 | InitAudio | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:109 | SUB InitAudio() |
| uxraylib_s100 | AudioReady | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:112 | FUNCTION AudioReady() AS I32 |
| uxraylib_s100 | CloseAudio | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:115 | SUB CloseAudio() |
| uxraylib_s100 | CloseWindow | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:118 | SUB CloseWindow() |
| uxraylib_s100 | IsWindowFullscreen | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:123 | FUNCTION IsWindowFullscreen() AS I32 |
| uxraylib_s100 | IsWindowFocused | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:126 | FUNCTION IsWindowFocused() AS I32 |
| uxraylib_s100 | IsWindowResized | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:129 | FUNCTION IsWindowResized() AS I32 |
| uxraylib_s100 | IsWindowMinimized | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:132 | FUNCTION IsWindowMinimized() AS I32 |
| uxraylib_s100 | IsWindowMaximized | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:135 | FUNCTION IsWindowMaximized() AS I32 |
| uxraylib_s100 | ToggleFullscreen | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:138 | SUB ToggleFullscreen() |
| uxraylib_s100 | SetWindowTitle | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:141 | SUB SetWindowTitle(title AS STRING) |
| uxraylib_s100 | SetWindowSize | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:144 | SUB SetWindowSize(width AS I32, height AS I32) |
| uxraylib_s100 | SetWindowPosition | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:147 | SUB SetWindowPosition(x AS I32, y AS I32) |
| uxraylib_s100 | SetWindowMinSize | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:150 | SUB SetWindowMinSize(width AS I32, height AS I32) |
| uxraylib_s100 | GetScreenWidth | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:153 | FUNCTION GetScreenWidth() AS I32 |
| uxraylib_s100 | GetScreenHeight | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:156 | FUNCTION GetScreenHeight() AS I32 |
| uxraylib_s100 | GetFPS | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:159 | FUNCTION GetFPS() AS I32 |
| uxraylib_s100 | GetTime | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:162 | FUNCTION GetTime() AS F64 |
| uxraylib_s100 | SetConfigFlags | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:165 | SUB SetConfigFlags(flags AS U32) |
| uxraylib_s100 | TakeScreenshot | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:168 | SUB TakeScreenshot(fileName AS STRING) |
| uxraylib_s100 | WaitTime | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:171 | SUB WaitTime(seconds AS F64) |
| uxraylib_s100 | ShowCursor | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:176 | SUB ShowCursor() |
| uxraylib_s100 | HideCursor | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:179 | SUB HideCursor() |
| uxraylib_s100 | IsCursorHidden | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:182 | FUNCTION IsCursorHidden() AS I32 |
| uxraylib_s100 | EnableCursor | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:185 | SUB EnableCursor() |
| uxraylib_s100 | DisableCursor | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:188 | SUB DisableCursor() |
| uxraylib_s100 | SetRandomSeed | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:193 | SUB SetRandomSeed(seed AS U32) |
| uxraylib_s100 | GetRandomValue | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:196 | FUNCTION GetRandomValue(minVal AS I32, maxVal AS I32) AS I32 |
| uxraylib_s100 | KeyReleased | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:201 | FUNCTION KeyReleased(key AS I32) AS I32 |
| uxraylib_s100 | KeyUp | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:204 | FUNCTION KeyUp(key AS I32) AS I32 |
| uxraylib_s100 | GetKeyPressed | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:207 | FUNCTION GetKeyPressed() AS I32 |
| uxraylib_s100 | GetCharPressed | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:210 | FUNCTION GetCharPressed() AS I32 |
| uxraylib_s100 | SetExitKey | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:213 | SUB SetExitKey(key AS I32) |
| uxraylib_s100 | MouseButtonPressed | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:218 | FUNCTION MouseButtonPressed(button AS I32) AS I32 |
| uxraylib_s100 | MouseButtonDown | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:221 | FUNCTION MouseButtonDown(button AS I32) AS I32 |
| uxraylib_s100 | MouseButtonReleased | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:224 | FUNCTION MouseButtonReleased(button AS I32) AS I32 |
| uxraylib_s100 | MouseButtonUp | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:227 | FUNCTION MouseButtonUp(button AS I32) AS I32 |
| uxraylib_s100 | GetMouseX | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:230 | FUNCTION GetMouseX() AS I32 |
| uxraylib_s100 | GetMouseY | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:233 | FUNCTION GetMouseY() AS I32 |
| uxraylib_s100 | SetMousePosition | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:236 | SUB SetMousePosition(x AS I32, y AS I32) |
| uxraylib_s100 | GetMouseWheelMove | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:239 | FUNCTION GetMouseWheelMove() AS F64 |
| uxraylib_s100 | DrawPixel | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:244 | SUB DrawPixel(x AS I32, y AS I32, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib_s100 | DrawLine | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:247 | SUB DrawLine(x1 AS F64, y1 AS F64, x2 AS F64, y2 AS F64, thick AS F64, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib_s100 | DrawCircleLines | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:250 | SUB DrawCircleLines(x AS F64, y AS F64, radius AS F64, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib_s100 | DrawCircleGradient | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:254 | SUB DrawCircleGradient(x AS F64, y AS F64, radius AS F64, color1 AS U32, color2 AS U32) |
| uxraylib_s100 | DrawEllipse | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:257 | SUB DrawEllipse(x AS F64, y AS F64, radiusH AS F64, radiusV AS F64, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib_s100 | DrawEllipseLines | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:260 | SUB DrawEllipseLines(x AS F64, y AS F64, radiusH AS F64, radiusV AS F64, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib_s100 | DrawRectangleLines | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:263 | SUB DrawRectangleLines(x AS F64, y AS F64, width AS F64, height AS F64, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib_s100 | DrawRectangleRounded | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:266 | SUB DrawRectangleRounded(x AS F64, y AS F64, width AS F64, height AS F64, roundness AS F64, segments AS I32, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib_s100 | DrawRectangleGradientV | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:270 | SUB DrawRectangleGradientV(x AS F64, y AS F64, width AS F64, height AS F64, color1 AS U32, color2 AS U32) |
| uxraylib_s100 | DrawRectangleGradientH | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:273 | SUB DrawRectangleGradientH(x AS F64, y AS F64, width AS F64, height AS F64, color1 AS U32, color2 AS U32) |
| uxraylib_s100 | DrawTriangle | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:276 | SUB DrawTriangle(x1 AS F64, y1 AS F64, x2 AS F64, y2 AS F64, x3 AS F64, y3 AS F64, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib_s100 | DrawTriangleLines | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:279 | SUB DrawTriangleLines(x1 AS F64, y1 AS F64, x2 AS F64, y2 AS F64, x3 AS F64, y3 AS F64, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib_s100 | DrawPoly | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:282 | SUB DrawPoly(x AS F64, y AS F64, sides AS I32, radius AS F64, rotation AS F64, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib_s100 | DrawPolyLines | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:285 | SUB DrawPolyLines(x AS F64, y AS F64, sides AS I32, radius AS F64, rotation AS F64, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib_s100 | CollisionCircleRec | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:290 | FUNCTION CollisionCircleRec(cx AS F64, cy AS F64, radius AS F64, rx AS F64, ry AS F64, rw AS F64, rh AS F64) AS I32 |
| uxraylib_s100 | CollisionPointRec | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:293 | FUNCTION CollisionPointRec(px AS F64, py AS F64, rx AS F64, ry AS F64, rw AS F64, rh AS F64) AS I32 |
| uxraylib_s100 | CollisionPointCircle | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:296 | FUNCTION CollisionPointCircle(px AS F64, py AS F64, cx AS F64, cy AS F64, radius AS F64) AS I32 |
| uxraylib_s100 | CollisionPointTriangle | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:299 | FUNCTION CollisionPointTriangle(px AS F64, py AS F64, x1 AS F64, y1 AS F64, x2 AS F64, y2 AS F64, x3 AS F64, y3 AS F64) AS I32 |
| uxraylib_s100 | MeasureText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:304 | FUNCTION MeasureText(text AS STRING, fontSize AS I32) AS I32 |
| uxraylib_s100 | DrawFPS | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:307 | SUB DrawFPS(x AS I32, y AS I32) |
| uxraylib_s100 | TextureValid | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:312 | FUNCTION TextureValid(handle AS I32) AS I32 |
| uxraylib_s100 | DrawTexture | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:315 | SUB DrawTexture(handle AS I32, x AS F64, y AS F64, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib_s100 | DrawTextureEx | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:318 | SUB DrawTextureEx(handle AS I32, x AS F64, y AS F64, rotation AS F64, scale AS F64, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib_s100 | LoadSound | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:323 | FUNCTION LoadSound(path AS STRING) AS I32 |
| uxraylib_s100 | PlaySound | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:326 | SUB PlaySound(handle AS I32) |
| uxraylib_s100 | StopSound | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:329 | SUB StopSound(handle AS I32) |
| uxraylib_s100 | PauseSound | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:332 | SUB PauseSound(handle AS I32) |
| uxraylib_s100 | ResumeSound | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s100/uxraylib.bas:335 | SUB ResumeSound(handle AS I32) |
| uxraylib_s60 | AdapterVersion | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:16 | FUNCTION AdapterVersion() AS I32 |
| uxraylib_s60 | RaylibVersion | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:19 | FUNCTION RaylibVersion() AS STRING |
| uxraylib_s60 | RayguiVersion | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:22 | FUNCTION RayguiVersion() AS STRING |
| uxraylib_s60 | RectangleArea | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:25 | FUNCTION RectangleArea(width AS F64, height AS F64) AS F64 |
| uxraylib_s60 | ColorRGBA | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:28 | FUNCTION ColorRGBA(r AS I32, g AS I32, b AS I32, a AS I32) AS U32 |
| uxraylib_s60 | InitWindow | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:31 | SUB InitWindow(width AS I32, height AS I32, title AS STRING) |
| uxraylib_s60 | WindowShouldClose | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:34 | FUNCTION WindowShouldClose() AS I32 |
| uxraylib_s60 | WindowReady | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:37 | FUNCTION WindowReady() AS I32 |
| uxraylib_s60 | SetTargetFPS | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:40 | SUB SetTargetFPS(fps AS I32) |
| uxraylib_s60 | FrameTime | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:43 | FUNCTION FrameTime() AS F64 |
| uxraylib_s60 | KeyDown | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:46 | FUNCTION KeyDown(key AS I32) AS I32 |
| uxraylib_s60 | KeyPressed | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:49 | FUNCTION KeyPressed(key AS I32) AS I32 |
| uxraylib_s60 | BeginDrawing | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:52 | SUB BeginDrawing() |
| uxraylib_s60 | EndDrawing | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:55 | SUB EndDrawing() |
| uxraylib_s60 | ClearBackground | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:58 | SUB ClearBackground(r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib_s60 | DrawText | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:61 | SUB DrawText(text AS STRING, x AS I32, y AS I32, fontSize AS I32, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib_s60 | DrawCircle | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:64 | SUB DrawCircle(x AS F64, y AS F64, radius AS F64, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib_s60 | DrawRectangle | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:67 | SUB DrawRectangle(x AS F64, y AS F64, width AS F64, height AS F64, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib_s60 | CircleCollision | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:70 | FUNCTION CircleCollision(ax AS F64, ay AS F64, ar AS F64, bx AS F64, by AS F64, br AS F64) AS I32 |
| uxraylib_s60 | LoadTexture | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:73 | FUNCTION LoadTexture(path AS STRING) AS I32 |
| uxraylib_s60 | TextureWidth | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:76 | FUNCTION TextureWidth(handle AS I32) AS I32 |
| uxraylib_s60 | TextureHeight | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:79 | FUNCTION TextureHeight(handle AS I32) AS I32 |
| uxraylib_s60 | UnloadTexture | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:82 | SUB UnloadTexture(handle AS I32) |
| uxraylib_s60 | LoadFont | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:85 | FUNCTION LoadFont(path AS STRING) AS I32 |
| uxraylib_s60 | DrawFont | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:88 | SUB DrawFont(handle AS I32, text AS STRING, x AS F64, y AS F64, size AS F64, spacing AS F64, r AS I32, g AS I32, b AS I32, a AS I32) |
| uxraylib_s60 | UnloadFont | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:91 | SUB UnloadFont(handle AS I32) |
| uxraylib_s60 | SetCameraScroll | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:94 | SUB SetCameraScroll(x AS F64, y AS F64) |
| uxraylib_s60 | DrawSprite | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:97 | SUB DrawSprite(handle AS I32, sourceX AS F64, sourceY AS F64, sourceWidth AS F64, sourceHeight AS F64, worldX AS F64, worldY AS F64, scale AS F64, rotation AS F64) |
| uxraylib_s60 | RectCollision | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:100 | FUNCTION RectCollision(ax AS F64, ay AS F64, aw AS F64, ah AS F64, bx AS F64, by AS F64, bw AS F64, bh AS F64) AS I32 |
| uxraylib_s60 | SpriteFrame | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:103 | FUNCTION SpriteFrame(frame AS I32, frameCount AS I32) AS I32 |
| uxraylib_s60 | GuiButton | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:106 | FUNCTION GuiButton(x AS F64, y AS F64, width AS F64, height AS F64, text AS STRING) AS I32 |
| uxraylib_s60 | InitAudio | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:109 | SUB InitAudio() |
| uxraylib_s60 | AudioReady | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:112 | FUNCTION AudioReady() AS I32 |
| uxraylib_s60 | CloseAudio | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:115 | SUB CloseAudio() |
| uxraylib_s60 | CloseWindow | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:118 | SUB CloseWindow() |
| uxraylib_s60 | IsWindowFullscreen | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:123 | FUNCTION IsWindowFullscreen() AS I32 |
| uxraylib_s60 | IsWindowFocused | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:126 | FUNCTION IsWindowFocused() AS I32 |
| uxraylib_s60 | IsWindowResized | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:129 | FUNCTION IsWindowResized() AS I32 |
| uxraylib_s60 | IsWindowMinimized | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:132 | FUNCTION IsWindowMinimized() AS I32 |
| uxraylib_s60 | IsWindowMaximized | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:135 | FUNCTION IsWindowMaximized() AS I32 |
| uxraylib_s60 | ToggleFullscreen | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:138 | SUB ToggleFullscreen() |
| uxraylib_s60 | SetWindowTitle | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:141 | SUB SetWindowTitle(title AS STRING) |
| uxraylib_s60 | SetWindowSize | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:144 | SUB SetWindowSize(width AS I32, height AS I32) |
| uxraylib_s60 | SetWindowPosition | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:147 | SUB SetWindowPosition(x AS I32, y AS I32) |
| uxraylib_s60 | SetWindowMinSize | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:150 | SUB SetWindowMinSize(width AS I32, height AS I32) |
| uxraylib_s60 | GetScreenWidth | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:153 | FUNCTION GetScreenWidth() AS I32 |
| uxraylib_s60 | GetScreenHeight | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:156 | FUNCTION GetScreenHeight() AS I32 |
| uxraylib_s60 | GetFPS | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:159 | FUNCTION GetFPS() AS I32 |
| uxraylib_s60 | GetTime | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:162 | FUNCTION GetTime() AS F64 |
| uxraylib_s60 | SetConfigFlags | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:165 | SUB SetConfigFlags(flags AS U32) |
| uxraylib_s60 | TakeScreenshot | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:168 | SUB TakeScreenshot(fileName AS STRING) |
| uxraylib_s60 | WaitTime | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:171 | SUB WaitTime(seconds AS F64) |
| uxraylib_s60 | ShowCursor | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:176 | SUB ShowCursor() |
| uxraylib_s60 | HideCursor | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:179 | SUB HideCursor() |
| uxraylib_s60 | IsCursorHidden | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:182 | FUNCTION IsCursorHidden() AS I32 |
| uxraylib_s60 | EnableCursor | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:185 | SUB EnableCursor() |
| uxraylib_s60 | DisableCursor | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:188 | SUB DisableCursor() |
| uxraylib_s60 | SetRandomSeed | SUB | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:193 | SUB SetRandomSeed(seed AS U32) |
| uxraylib_s60 | GetRandomValue | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:196 | FUNCTION GetRandomValue(minVal AS I32, maxVal AS I32) AS I32 |
| uxraylib_s60 | KeyReleased | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxraylib_s60/uxraylib.bas:201 | FUNCTION KeyReleased(key AS I32) AS I32 |
| uxregex | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxregex/uxregex.bas:3 | FUNCTION Version() AS STRING |
| uxregex | Compile | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxregex/uxregex.bas:7 | FUNCTION Compile(pattern AS STRING, options AS U32) AS U64 |
| uxregex | Free | SUB | H | H | H | H | H | H | H | U | libsx/uxregex/uxregex.bas:11 | SUB Free(regex AS U64) |
| uxregex | Match | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxregex/uxregex.bas:15 | FUNCTION Match(regex AS U64, subject AS STRING, startOffset AS U64, options AS U32) AS I32 |
| uxregex | IsMatch | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxregex/uxregex.bas:19 | FUNCTION IsMatch(regex AS U64, subject AS STRING) AS I32 |
| uxregex | GroupCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxregex/uxregex.bas:23 | FUNCTION GroupCount(regex AS U64) AS I32 |
| uxregex | GroupStart | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxregex/uxregex.bas:27 | FUNCTION GroupStart(regex AS U64, group AS I32) AS I64 |
| uxregex | GroupEnd | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxregex/uxregex.bas:31 | FUNCTION GroupEnd(regex AS U64, group AS I32) AS I64 |
| uxregex | GroupText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxregex/uxregex.bas:35 | FUNCTION GroupText(regex AS U64, subject AS STRING, group AS I32) AS STRING |
| uxregex | ErrorText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxregex/uxregex.bas:39 | FUNCTION ErrorText(regex AS U64) AS STRING |
| uxregex | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxregex/uxregex_easy.bas:3 | FUNCTION Version() AS STRING |
| uxregex | Compile | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxregex/uxregex_easy.bas:7 | FUNCTION Compile(pattern AS STRING, options AS U32) AS U64 |
| uxregex | Free | SUB | H | H | H | H | H | H | H | U | libsx/uxregex/uxregex_easy.bas:11 | SUB Free(regex AS U64) |
| uxregex | Match | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxregex/uxregex_easy.bas:15 | FUNCTION Match(regex AS U64, subject AS STRING, startOffset AS U64, options AS U32) AS I32 |
| uxregex | IsMatch | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxregex/uxregex_easy.bas:19 | FUNCTION IsMatch(regex AS U64, subject AS STRING) AS I32 |
| uxregex | GroupCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxregex/uxregex_easy.bas:23 | FUNCTION GroupCount(regex AS U64) AS I32 |
| uxregex | GroupStart | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxregex/uxregex_easy.bas:27 | FUNCTION GroupStart(regex AS U64, group AS I32) AS I64 |
| uxregex | GroupEnd | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxregex/uxregex_easy.bas:31 | FUNCTION GroupEnd(regex AS U64, group AS I32) AS I64 |
| uxregex | GroupText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxregex/uxregex_easy.bas:35 | FUNCTION GroupText(regex AS U64, subject AS STRING, group AS I32) AS STRING |
| uxregex | ErrorText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxregex/uxregex_easy.bas:39 | FUNCTION ErrorText(regex AS U64) AS STRING |
| uxscalar_module | uxscalar_init | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxscalar_module/uxscalar_module.bas:9 | FUNCTION uxscalar_init() AS I32 |
| uxscalar_module | uxscalar_add | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxscalar_module/uxscalar_module.bas:13 | FUNCTION uxscalar_add(leftValue AS I32, rightValue AS I32) AS I32 |
| uxscalar_module | uxscalar_shutdown | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxscalar_module/uxscalar_module.bas:17 | FUNCTION uxscalar_shutdown() AS I32 |
| uxsdl3 | AdapterVersion | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:262 | FUNCTION AdapterVersion() AS I32 |
| uxsdl3 | RuntimeVersion | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:265 | FUNCTION RuntimeVersion() AS I32 |
| uxsdl3 | Revision | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:268 | FUNCTION Revision() AS STRING |
| uxsdl3 | Init | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:271 | FUNCTION Init(flags AS U32) AS I32 |
| uxsdl3 | Quit | SUB | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:274 | SUB Quit() |
| uxsdl3 | LastError | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:277 | FUNCTION LastError() AS STRING |
| uxsdl3 | CreateWindow | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:283 | FUNCTION CreateWindow(title AS STRING, w AS I32, h AS I32, flags AS U64) AS I64 |
| uxsdl3 | DestroyWindow | SUB | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:286 | SUB DestroyWindow(handle AS I64) |
| uxsdl3 | SetWindowTitle | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:289 | FUNCTION SetWindowTitle(handle AS I64, title AS STRING) AS I32 |
| uxsdl3 | SetWindowSize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:292 | FUNCTION SetWindowSize(handle AS I64, w AS I32, h AS I32) AS I32 |
| uxsdl3 | GetWindowWidth | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:295 | FUNCTION GetWindowWidth(handle AS I64) AS I32 |
| uxsdl3 | GetWindowHeight | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:298 | FUNCTION GetWindowHeight(handle AS I64) AS I32 |
| uxsdl3 | ShowWindow | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:301 | FUNCTION ShowWindow(handle AS I64) AS I32 |
| uxsdl3 | HideWindow | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:304 | FUNCTION HideWindow(handle AS I64) AS I32 |
| uxsdl3 | CreateRenderer | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:309 | FUNCTION CreateRenderer(windowHandle AS I64, name AS STRING) AS I64 |
| uxsdl3 | DestroyRenderer | SUB | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:312 | SUB DestroyRenderer(handle AS I64) |
| uxsdl3 | SetRenderDrawColor | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:315 | FUNCTION SetRenderDrawColor(handle AS I64, r AS I32, g AS I32, b AS I32, a AS I32) AS I32 |
| uxsdl3 | RenderClear | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:318 | FUNCTION RenderClear(handle AS I64) AS I32 |
| uxsdl3 | RenderPresent | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:321 | FUNCTION RenderPresent(handle AS I64) AS I32 |
| uxsdl3 | RenderFillRect | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:324 | FUNCTION RenderFillRect(handle AS I64, x AS F64, y AS F64, w AS F64, h AS F64) AS I32 |
| uxsdl3 | RenderRect | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:327 | FUNCTION RenderRect(handle AS I64, x AS F64, y AS F64, w AS F64, h AS F64) AS I32 |
| uxsdl3 | RenderLine | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:330 | FUNCTION RenderLine(handle AS I64, x1 AS F64, y1 AS F64, x2 AS F64, y2 AS F64) AS I32 |
| uxsdl3 | RenderPoint | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:333 | FUNCTION RenderPoint(handle AS I64, x AS F64, y AS F64) AS I32 |
| uxsdl3 | PumpEvents | SUB | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:338 | SUB PumpEvents() |
| uxsdl3 | ShouldQuit | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:341 | FUNCTION ShouldQuit() AS I32 |
| uxsdl3 | KeyDown | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:344 | FUNCTION KeyDown(scancode AS I32) AS I32 |
| uxsdl3 | GetMouseX | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:347 | FUNCTION GetMouseX() AS I32 |
| uxsdl3 | GetMouseY | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:350 | FUNCTION GetMouseY() AS I32 |
| uxsdl3 | MouseButtonDown | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:353 | FUNCTION MouseButtonDown(button AS I32) AS I32 |
| uxsdl3 | GetTicks | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:358 | FUNCTION GetTicks() AS I64 |
| uxsdl3 | Delay | SUB | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:361 | SUB Delay(ms AS I32) |
| uxsdl3 | LoadTexture | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:366 | FUNCTION LoadTexture(rendererHandle AS I64, bmpPath AS STRING) AS I64 |
| uxsdl3 | DestroyTexture | SUB | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:369 | SUB DestroyTexture(handle AS I64) |
| uxsdl3 | GetTextureWidth | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:372 | FUNCTION GetTextureWidth(handle AS I64) AS I32 |
| uxsdl3 | GetTextureHeight | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:375 | FUNCTION GetTextureHeight(handle AS I64) AS I32 |
| uxsdl3 | RenderTexture | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:378 | FUNCTION RenderTexture(rendererHandle AS I64, textureHandle AS I64, x AS F64, y AS F64, w AS F64, h AS F64) AS I32 |
| uxsdl3 | WindowResized | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:383 | FUNCTION WindowResized() AS I32 |
| uxsdl3 | GetMouseWheelY | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:386 | FUNCTION GetMouseWheelY() AS F64 |
| uxsdl3 | LoadSound | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:393 | FUNCTION LoadSound(wavPath AS STRING) AS I32 |
| uxsdl3 | PlaySound | SUB | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:396 | SUB PlaySound(handle AS I32) |
| uxsdl3 | StopSound | SUB | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:399 | SUB StopSound(handle AS I32) |
| uxsdl3 | UnloadSound | SUB | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:402 | SUB UnloadSound(handle AS I32) |
| uxsdl3 | SetClipboardText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:407 | FUNCTION SetClipboardText(txt AS STRING) AS I32 |
| uxsdl3 | GetClipboardText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:410 | FUNCTION GetClipboardText() AS STRING |
| uxsdl3 | HasClipboardText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:413 | FUNCTION HasClipboardText() AS I32 |
| uxsdl3 | StartTextInput | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:418 | FUNCTION StartTextInput(winHandle AS I64) AS I32 |
| uxsdl3 | StopTextInput | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:421 | FUNCTION StopTextInput(winHandle AS I64) AS I32 |
| uxsdl3 | TextInputActive | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:424 | FUNCTION TextInputActive(winHandle AS I64) AS I32 |
| uxsdl3 | SetTextInputArea | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:428 | FUNCTION SetTextInputArea(winHandle AS I64, x AS I32, y AS I32, w AS I32, h AS I32, cursor AS I32) AS I32 |
| uxsdl3 | TakeTextInput | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:432 | FUNCTION TakeTextInput() AS STRING |
| uxsdl3 | PushTextInput | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:436 | FUNCTION PushTextInput(txt AS STRING) AS I32 |
| uxsdl3 | GetScancodeName | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:439 | FUNCTION GetScancodeName(scancode AS I32) AS STRING |
| uxsdl3 | GetModState | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:443 | FUNCTION GetModState() AS I32 |
| uxsdl3 | JoystickCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:476 | FUNCTION JoystickCount() AS I32 |
| uxsdl3 | JoystickIdAt | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:479 | FUNCTION JoystickIdAt(idx AS I32) AS I32 |
| uxsdl3 | OpenJoystick | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:482 | FUNCTION OpenJoystick(instanceId AS I32) AS I32 |
| uxsdl3 | CloseJoystick | SUB | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:485 | SUB CloseJoystick(handle AS I32) |
| uxsdl3 | JoystickConnected | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:488 | FUNCTION JoystickConnected(handle AS I32) AS I32 |
| uxsdl3 | JoystickName | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:491 | FUNCTION JoystickName(handle AS I32) AS STRING |
| uxsdl3 | JoystickNumAxes | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:494 | FUNCTION JoystickNumAxes(handle AS I32) AS I32 |
| uxsdl3 | JoystickNumButtons | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:497 | FUNCTION JoystickNumButtons(handle AS I32) AS I32 |
| uxsdl3 | JoystickNumHats | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:500 | FUNCTION JoystickNumHats(handle AS I32) AS I32 |
| uxsdl3 | JoystickAxis | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:504 | FUNCTION JoystickAxis(handle AS I32, axis AS I32) AS I32 |
| uxsdl3 | JoystickButton | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:507 | FUNCTION JoystickButton(handle AS I32, button AS I32) AS I32 |
| uxsdl3 | JoystickHat | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:511 | FUNCTION JoystickHat(handle AS I32, hat AS I32) AS I32 |
| uxsdl3 | GamepadCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:515 | FUNCTION GamepadCount() AS I32 |
| uxsdl3 | GamepadIdAt | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:518 | FUNCTION GamepadIdAt(idx AS I32) AS I32 |
| uxsdl3 | IsGamepad | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:521 | FUNCTION IsGamepad(instanceId AS I32) AS I32 |
| uxsdl3 | OpenGamepad | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:524 | FUNCTION OpenGamepad(instanceId AS I32) AS I32 |
| uxsdl3 | CloseGamepad | SUB | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:527 | SUB CloseGamepad(handle AS I32) |
| uxsdl3 | GamepadConnected | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:530 | FUNCTION GamepadConnected(handle AS I32) AS I32 |
| uxsdl3 | GamepadInstanceId | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:533 | FUNCTION GamepadInstanceId(handle AS I32) AS I32 |
| uxsdl3 | GamepadName | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:536 | FUNCTION GamepadName(handle AS I32) AS STRING |
| uxsdl3 | GamepadVendor | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:539 | FUNCTION GamepadVendor(handle AS I32) AS I32 |
| uxsdl3 | GamepadProduct | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:542 | FUNCTION GamepadProduct(handle AS I32) AS I32 |
| uxsdl3 | GamepadButton | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:545 | FUNCTION GamepadButton(handle AS I32, button AS I32) AS I32 |
| uxsdl3 | GamepadAxis | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:549 | FUNCTION GamepadAxis(handle AS I32, axis AS I32) AS I32 |
| uxsdl3 | GamepadAxisNorm | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:553 | FUNCTION GamepadAxisNorm(handle AS I32, axis AS I32) AS F64 |
| uxsdl3 | GamepadRumble | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:557 | FUNCTION GamepadRumble(handle AS I32, low AS I32, high AS I32, ms AS I32) AS I32 |
| uxsdl3 | AttachVirtualJoystick | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:563 | FUNCTION AttachVirtualJoystick(axes AS I32, buttons AS I32, hats AS I32) AS I32 |
| uxsdl3 | AttachVirtualGamepad | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:566 | FUNCTION AttachVirtualGamepad() AS I32 |
| uxsdl3 | DetachVirtual | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:569 | FUNCTION DetachVirtual(instanceId AS I32) AS I32 |
| uxsdl3 | SetVirtualJoystickAxis | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:572 | FUNCTION SetVirtualJoystickAxis(handle AS I32, axis AS I32, value AS I32) AS I32 |
| uxsdl3 | SetVirtualJoystickButton | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:575 | FUNCTION SetVirtualJoystickButton(handle AS I32, button AS I32, down AS I32) AS I32 |
| uxsdl3 | SetVirtualJoystickHat | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:578 | FUNCTION SetVirtualJoystickHat(handle AS I32, hat AS I32, value AS I32) AS I32 |
| uxsdl3 | SetVirtualGamepadAxis | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:581 | FUNCTION SetVirtualGamepadAxis(handle AS I32, axis AS I32, value AS I32) AS I32 |
| uxsdl3 | SetVirtualGamepadButton | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:584 | FUNCTION SetVirtualGamepadButton(handle AS I32, button AS I32, down AS I32) AS I32 |
| uxsdl3 | ClearQuit | SUB | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:721 | SUB ClearQuit() |
| uxsdl3 | WindowEvents | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:727 | FUNCTION WindowEvents() AS I32 |
| uxsdl3 | GetMouseWheelX | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:730 | FUNCTION GetMouseWheelX() AS F64 |
| uxsdl3 | KeyPressed | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:733 | FUNCTION KeyPressed(scancode AS I32) AS I32 |
| uxsdl3 | KeyReleased | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:736 | FUNCTION KeyReleased(scancode AS I32) AS I32 |
| uxsdl3 | LastKey | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:739 | FUNCTION LastKey() AS I32 |
| uxsdl3 | MouseButtonPressed | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:742 | FUNCTION MouseButtonPressed(button AS I32) AS I32 |
| uxsdl3 | MouseButtonReleased | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:745 | FUNCTION MouseButtonReleased(button AS I32) AS I32 |
| uxsdl3 | MouseRelX | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:748 | FUNCTION MouseRelX() AS F64 |
| uxsdl3 | MouseRelY | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:751 | FUNCTION MouseRelY() AS F64 |
| uxsdl3 | TakeDeviceEvents | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:756 | FUNCTION TakeDeviceEvents(which AS I32) AS I32 |
| uxsdl3 | DropCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:760 | FUNCTION DropCount() AS I32 |
| uxsdl3 | TakeDrop | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:763 | FUNCTION TakeDrop() AS STRING |
| uxsdl3 | PushDrop | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:767 | FUNCTION PushDrop(text AS STRING) AS I32 |
| uxsdl3 | PushQuit | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:770 | FUNCTION PushQuit() AS I32 |
| uxsdl3 | PushKey | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:773 | FUNCTION PushKey(scancode AS I32, down AS I32) AS I32 |
| uxsdl3 | PushMouseButton | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:776 | FUNCTION PushMouseButton(button AS I32, down AS I32, x AS F64, y AS F64) AS I32 |
| uxsdl3 | PushMouseMotion | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:779 | FUNCTION PushMouseMotion(x AS F64, y AS F64, xrel AS F64, yrel AS F64) AS I32 |
| uxsdl3 | PushMouseWheel | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:782 | FUNCTION PushMouseWheel(x AS F64, y AS F64) AS I32 |
| uxsdl3 | FlushEvents | SUB | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:785 | SUB FlushEvents() |
| uxsdl3 | CreateTone | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:790 | FUNCTION CreateTone(freqHz AS I32, ms AS I32, volume AS F64) AS I32 |
| uxsdl3 | PauseSound | SUB | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:793 | SUB PauseSound(handle AS I32) |
| uxsdl3 | ResumeSound | SUB | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:796 | SUB ResumeSound(handle AS I32) |
| uxsdl3 | SaveSoundWAV | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:800 | FUNCTION SaveSoundWAV(handle AS I32, path AS STRING) AS I32 |
| uxsdl3 | IsSoundPlaying | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:803 | FUNCTION IsSoundPlaying(handle AS I32) AS I32 |
| uxsdl3 | IsSoundPaused | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:806 | FUNCTION IsSoundPaused(handle AS I32) AS I32 |
| uxsdl3 | SetSoundLoop | SUB | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:809 | SUB SetSoundLoop(handle AS I32, looping AS I32) |
| uxsdl3 | GetSoundLoop | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:812 | FUNCTION GetSoundLoop(handle AS I32) AS I32 |
| uxsdl3 | SetSoundVolume | SUB | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:816 | SUB SetSoundVolume(handle AS I32, volume AS F64) |
| uxsdl3 | GetSoundVolume | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:819 | FUNCTION GetSoundVolume(handle AS I32) AS F64 |
| uxsdl3 | SetMasterVolume | SUB | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:822 | SUB SetMasterVolume(volume AS F64) |
| uxsdl3 | GetMasterVolume | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:825 | FUNCTION GetMasterVolume() AS F64 |
| uxsdl3 | SoundLengthMs | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:828 | FUNCTION SoundLengthMs(handle AS I32) AS I32 |
| uxsdl3 | SoundRemainingMs | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:831 | FUNCTION SoundRemainingMs(handle AS I32) AS I32 |
| uxsdl3 | SoundFrequency | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:834 | FUNCTION SoundFrequency(handle AS I32) AS I32 |
| uxsdl3 | SoundChannels | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:837 | FUNCTION SoundChannels(handle AS I32) AS I32 |
| uxsdl3 | AudioDeviceCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:840 | FUNCTION AudioDeviceCount(recording AS I32) AS I32 |
| uxsdl3 | AudioDeviceName | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:843 | FUNCTION AudioDeviceName(recording AS I32, index AS I32) AS STRING |
| uxsdl3 | AudioDriverCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:846 | FUNCTION AudioDriverCount() AS I32 |
| uxsdl3 | AudioDriverName | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:849 | FUNCTION AudioDriverName(index AS I32) AS STRING |
| uxsdl3 | CurrentAudioDriver | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:852 | FUNCTION CurrentAudioDriver() AS STRING |
| uxsdl3 | InitSubSystem | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:855 | FUNCTION InitSubSystem(flags AS U32) AS I32 |
| uxsdl3 | QuitSubSystem | SUB | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:858 | SUB QuitSubSystem(flags AS U32) |
| uxsdl3 | WasInit | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:861 | FUNCTION WasInit(flags AS U32) AS I32 |
| uxsdl3 | ClearError | SUB | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:864 | SUB ClearError() |
| uxsdl3 | GetPlatform | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:867 | FUNCTION GetPlatform() AS STRING |
| uxsdl3 | SetAppMetadata | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:870 | FUNCTION SetAppMetadata(name AS STRING, version AS STRING, identifier AS STRING) AS I32 |
| uxsdl3 | GetAppMetadata | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:874 | FUNCTION GetAppMetadata(which AS I32) AS STRING |
| uxsdl3 | SetHint | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:877 | FUNCTION SetHint(name AS STRING, value AS STRING) AS I32 |
| uxsdl3 | GetHint | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:880 | FUNCTION GetHint(name AS STRING) AS STRING |
| uxsdl3 | DisplayCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:883 | FUNCTION DisplayCount() AS I32 |
| uxsdl3 | DisplayIdAt | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:886 | FUNCTION DisplayIdAt(index AS I32) AS I32 |
| uxsdl3 | PrimaryDisplay | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:889 | FUNCTION PrimaryDisplay() AS I32 |
| uxsdl3 | DisplayName | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:892 | FUNCTION DisplayName(displayId AS I32) AS STRING |
| uxsdl3 | DisplayBounds | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:896 | FUNCTION DisplayBounds(displayId AS I32, which AS I32) AS I32 |
| uxsdl3 | DisplayUsableBounds | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:899 | FUNCTION DisplayUsableBounds(displayId AS I32, which AS I32) AS I32 |
| uxsdl3 | DisplayMode | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:903 | FUNCTION DisplayMode(displayId AS I32, which AS I32) AS I32 |
| uxsdl3 | DisplayContentScale | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:906 | FUNCTION DisplayContentScale(displayId AS I32) AS F64 |
| uxsdl3 | DisplayOrientation | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:909 | FUNCTION DisplayOrientation(displayId AS I32) AS I32 |
| uxsdl3 | VideoDriverCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:912 | FUNCTION VideoDriverCount() AS I32 |
| uxsdl3 | VideoDriverName | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:915 | FUNCTION VideoDriverName(index AS I32) AS STRING |
| uxsdl3 | CurrentVideoDriver | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:918 | FUNCTION CurrentVideoDriver() AS STRING |
| uxsdl3 | ScreensaverEnabled | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:921 | FUNCTION ScreensaverEnabled() AS I32 |
| uxsdl3 | SetScreensaver | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:924 | FUNCTION SetScreensaver(enabled AS I32) AS I32 |
| uxsdl3 | SystemTheme | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:927 | FUNCTION SystemTheme() AS I32 |
| uxsdl3 | GetWindowTitle | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:930 | FUNCTION GetWindowTitle(handle AS I64) AS STRING |
| uxsdl3 | GetWindowPixelSize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:934 | FUNCTION GetWindowPixelSize(handle AS I64, which AS I32) AS I32 |
| uxsdl3 | SetWindowPosition | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:937 | FUNCTION SetWindowPosition(handle AS I64, x AS I32, y AS I32) AS I32 |
| uxsdl3 | GetWindowPosition | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:941 | FUNCTION GetWindowPosition(handle AS I64, which AS I32) AS I32 |
| uxsdl3 | SetWindowMinSize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:944 | FUNCTION SetWindowMinSize(handle AS I64, w AS I32, h AS I32) AS I32 |
| uxsdl3 | SetWindowMaxSize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:947 | FUNCTION SetWindowMaxSize(handle AS I64, w AS I32, h AS I32) AS I32 |
| uxsdl3 | GetWindowMinSize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:951 | FUNCTION GetWindowMinSize(handle AS I64, which AS I32) AS I32 |
| uxsdl3 | GetWindowMaxSize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:954 | FUNCTION GetWindowMaxSize(handle AS I64, which AS I32) AS I32 |
| uxsdl3 | SetWindowFullscreen | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:957 | FUNCTION SetWindowFullscreen(handle AS I64, fullscreen AS I32) AS I32 |
| uxsdl3 | GetWindowFlags | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:960 | FUNCTION GetWindowFlags(handle AS I64) AS I64 |
| uxsdl3 | SetWindowBordered | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:963 | FUNCTION SetWindowBordered(handle AS I64, bordered AS I32) AS I32 |
| uxsdl3 | SetWindowResizable | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:966 | FUNCTION SetWindowResizable(handle AS I64, resizable AS I32) AS I32 |
| uxsdl3 | SetWindowAlwaysOnTop | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:969 | FUNCTION SetWindowAlwaysOnTop(handle AS I64, onTop AS I32) AS I32 |
| uxsdl3 | SetWindowFocusable | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:972 | FUNCTION SetWindowFocusable(handle AS I64, focusable AS I32) AS I32 |
| uxsdl3 | MinimizeWindow | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:975 | FUNCTION MinimizeWindow(handle AS I64) AS I32 |
| uxsdl3 | MaximizeWindow | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:978 | FUNCTION MaximizeWindow(handle AS I64) AS I32 |
| uxsdl3 | RestoreWindow | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:981 | FUNCTION RestoreWindow(handle AS I64) AS I32 |
| uxsdl3 | RaiseWindow | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:984 | FUNCTION RaiseWindow(handle AS I64) AS I32 |
| uxsdl3 | SyncWindow | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:988 | FUNCTION SyncWindow(handle AS I64) AS I32 |
| uxsdl3 | SetWindowOpacity | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:991 | FUNCTION SetWindowOpacity(handle AS I64, opacity AS F64) AS I32 |
| uxsdl3 | GetWindowOpacity | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:994 | FUNCTION GetWindowOpacity(handle AS I64) AS F64 |
| uxsdl3 | WindowId | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:997 | FUNCTION WindowId(handle AS I64) AS I32 |
| uxsdl3 | WindowFromId | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1000 | FUNCTION WindowFromId(id AS I32) AS I64 |
| uxsdl3 | WindowDisplay | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1003 | FUNCTION WindowDisplay(handle AS I64) AS I32 |
| uxsdl3 | WindowDisplayScale | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1006 | FUNCTION WindowDisplayScale(handle AS I64) AS F64 |
| uxsdl3 | WindowPixelDensity | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1009 | FUNCTION WindowPixelDensity(handle AS I64) AS F64 |
| uxsdl3 | SetWindowMouseGrab | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1012 | FUNCTION SetWindowMouseGrab(handle AS I64, grabbed AS I32) AS I32 |
| uxsdl3 | GetWindowMouseGrab | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1015 | FUNCTION GetWindowMouseGrab(handle AS I64) AS I32 |
| uxsdl3 | SetWindowKeyboardGrab | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1018 | FUNCTION SetWindowKeyboardGrab(handle AS I64, grabbed AS I32) AS I32 |
| uxsdl3 | GetWindowKeyboardGrab | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1021 | FUNCTION GetWindowKeyboardGrab(handle AS I64) AS I32 |
| uxsdl3 | SetWindowRelativeMouse | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1024 | FUNCTION SetWindowRelativeMouse(handle AS I64, enabled AS I32) AS I32 |
| uxsdl3 | GetWindowRelativeMouse | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1027 | FUNCTION GetWindowRelativeMouse(handle AS I64) AS I32 |
| uxsdl3 | SetWindowIconBMP | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1030 | FUNCTION SetWindowIconBMP(handle AS I64, bmpPath AS STRING) AS I32 |
| uxsdl3 | FlashWindow | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1034 | FUNCTION FlashWindow(handle AS I64, operation AS I32) AS I32 |
| uxsdl3 | ShowCursor | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1037 | FUNCTION ShowCursor() AS I32 |
| uxsdl3 | HideCursor | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1040 | FUNCTION HideCursor() AS I32 |
| uxsdl3 | CursorVisible | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1043 | FUNCTION CursorVisible() AS I32 |
| uxsdl3 | SetSystemCursor | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1047 | FUNCTION SetSystemCursor(id AS I32) AS I32 |
| uxsdl3 | WarpMouseInWindow | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1050 | FUNCTION WarpMouseInWindow(handle AS I64, x AS F64, y AS F64) AS I32 |
| uxsdl3 | WarpMouseGlobal | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1053 | FUNCTION WarpMouseGlobal(x AS F64, y AS F64) AS I32 |
| uxsdl3 | CaptureMouse | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1056 | FUNCTION CaptureMouse(enabled AS I32) AS I32 |
| uxsdl3 | GlobalMouse | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1060 | FUNCTION GlobalMouse(which AS I32) AS I32 |
| uxsdl3 | HasMouse | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1063 | FUNCTION HasMouse() AS I32 |
| uxsdl3 | HasKeyboard | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1066 | FUNCTION HasKeyboard() AS I32 |
| uxsdl3 | MouseCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1069 | FUNCTION MouseCount() AS I32 |
| uxsdl3 | KeyboardCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1072 | FUNCTION KeyboardCount() AS I32 |
| uxsdl3 | ScancodeFromName | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1075 | FUNCTION ScancodeFromName(name AS STRING) AS I32 |
| uxsdl3 | KeyFromScancode | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1078 | FUNCTION KeyFromScancode(scancode AS I32) AS I32 |
| uxsdl3 | ScancodeFromKey | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1081 | FUNCTION ScancodeFromKey(keycode AS I32) AS I32 |
| uxsdl3 | KeyName | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1084 | FUNCTION KeyName(keycode AS I32) AS STRING |
| uxsdl3 | HasScreenKeyboard | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1087 | FUNCTION HasScreenKeyboard() AS I32 |
| uxsdl3 | SetModState | SUB | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1090 | SUB SetModState(mods AS I32) |
| uxsdl3 | RendererName | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1093 | FUNCTION RendererName(handle AS I64) AS STRING |
| uxsdl3 | RenderOutputSize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1097 | FUNCTION RenderOutputSize(handle AS I64, which AS I32) AS I32 |
| uxsdl3 | GetRenderDrawColor | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1101 | FUNCTION GetRenderDrawColor(handle AS I64, which AS I32) AS I32 |
| uxsdl3 | SetRenderDrawBlendMode | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1104 | FUNCTION SetRenderDrawBlendMode(handle AS I64, mode AS I32) AS I32 |
| uxsdl3 | GetRenderDrawBlendMode | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1108 | FUNCTION GetRenderDrawBlendMode(handle AS I64) AS I32 |
| uxsdl3 | SetRenderViewport | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1111 | FUNCTION SetRenderViewport(handle AS I64, x AS I32, y AS I32, w AS I32, h AS I32) AS I32 |
| uxsdl3 | ResetRenderViewport | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1114 | FUNCTION ResetRenderViewport(handle AS I64) AS I32 |
| uxsdl3 | GetRenderViewport | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1118 | FUNCTION GetRenderViewport(handle AS I64, which AS I32) AS I32 |
| uxsdl3 | SetRenderClipRect | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1121 | FUNCTION SetRenderClipRect(handle AS I64, x AS I32, y AS I32, w AS I32, h AS I32) AS I32 |
| uxsdl3 | DisableRenderClip | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1124 | FUNCTION DisableRenderClip(handle AS I64) AS I32 |
| uxsdl3 | RenderClipEnabled | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1127 | FUNCTION RenderClipEnabled(handle AS I64) AS I32 |
| uxsdl3 | GetRenderClipRect | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1131 | FUNCTION GetRenderClipRect(handle AS I64, which AS I32) AS I32 |
| uxsdl3 | SetRenderScale | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1134 | FUNCTION SetRenderScale(handle AS I64, sx AS F64, sy AS F64) AS I32 |
| uxsdl3 | GetRenderScale | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1138 | FUNCTION GetRenderScale(handle AS I64, which AS I32) AS F64 |
| uxsdl3 | SetRenderLogicalPresentation | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1142 | FUNCTION SetRenderLogicalPresentation(handle AS I64, w AS I32, h AS I32, mode AS I32) AS I32 |
| uxsdl3 | GetRenderLogicalSize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1146 | FUNCTION GetRenderLogicalSize(handle AS I64, which AS I32) AS I32 |
| uxsdl3 | GetRenderLogicalMode | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1149 | FUNCTION GetRenderLogicalMode(handle AS I64) AS I32 |
| uxsdl3 | SetRenderVSync | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1152 | FUNCTION SetRenderVSync(handle AS I64, vsync AS I32) AS I32 |
| uxsdl3 | GetRenderVSync | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1156 | FUNCTION GetRenderVSync(handle AS I64) AS I32 |
| uxsdl3 | RenderCoordsFromWindow | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1160 | FUNCTION RenderCoordsFromWindow(handle AS I64, wx AS F64, wy AS F64, which AS I32) AS F64 |
| uxsdl3 | RenderCoordsToWindow | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1163 | FUNCTION RenderCoordsToWindow(handle AS I64, x AS F64, y AS F64, which AS I32) AS F64 |
| uxsdl3 | RenderReadPixel | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1167 | FUNCTION RenderReadPixel(handle AS I64, x AS I32, y AS I32) AS U32 |
| uxsdl3 | RenderSaveBMP | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1171 | FUNCTION RenderSaveBMP(handle AS I64, path AS STRING) AS I32 |
| uxsdl3 | RenderDebugText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1175 | FUNCTION RenderDebugText(handle AS I64, x AS F64, y AS F64, text AS STRING) AS I32 |
| uxsdl3 | SetRenderTarget | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1179 | FUNCTION SetRenderTarget(handle AS I64, texture AS I64) AS I32 |
| uxsdl3 | CreateTexture | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1183 | FUNCTION CreateTexture(rendererHandle AS I64, w AS I32, h AS I32, access AS I32) AS I64 |
| uxsdl3 | TextureFill | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1187 | FUNCTION TextureFill(handle AS I64, rgba AS U32) AS I32 |
| uxsdl3 | TextureSetPixel | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1191 | FUNCTION TextureSetPixel(handle AS I64, x AS I32, y AS I32, rgba AS U32) AS I32 |
| uxsdl3 | TextureSetColorMod | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1194 | FUNCTION TextureSetColorMod(handle AS I64, r AS I32, g AS I32, b AS I32) AS I32 |
| uxsdl3 | TextureGetColorMod | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1198 | FUNCTION TextureGetColorMod(handle AS I64, which AS I32) AS I32 |
| uxsdl3 | TextureSetAlphaMod | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1201 | FUNCTION TextureSetAlphaMod(handle AS I64, a AS I32) AS I32 |
| uxsdl3 | TextureGetAlphaMod | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1204 | FUNCTION TextureGetAlphaMod(handle AS I64) AS I32 |
| uxsdl3 | TextureSetBlendMode | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1207 | FUNCTION TextureSetBlendMode(handle AS I64, mode AS I32) AS I32 |
| uxsdl3 | TextureGetBlendMode | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1211 | FUNCTION TextureGetBlendMode(handle AS I64) AS I32 |
| uxsdl3 | TextureSetScaleMode | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1214 | FUNCTION TextureSetScaleMode(handle AS I64, mode AS I32) AS I32 |
| uxsdl3 | TextureGetScaleMode | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1218 | FUNCTION TextureGetScaleMode(handle AS I64) AS I32 |
| uxsdl3 | RenderTextureRect | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1222 | FUNCTION RenderTextureRect(rendererHandle AS I64, textureHandle AS I64, sx AS F64, sy AS F64, sw AS F64, sh AS F64, dx AS F64, dy AS F64, dw AS F64, dh AS F64) AS I32 |
| uxsdl3 | RenderTextureRotated | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1228 | FUNCTION RenderTextureRotated(rendererHandle AS I64, textureHandle AS I64, dx AS F64, dy AS F64, dw AS F64, dh AS F64, angle AS F64, cx AS F64, cy AS F64, flipAndCenter AS I32) AS I32 |
| uxsdl3 | RenderTextureFrame | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1232 | FUNCTION RenderTextureFrame(rendererHandle AS I64, textureHandle AS I64, frameW AS I32, frameH AS I32, frameIndex AS I32, dx AS F64, dy AS F64, dw AS F64, dh AS F64) AS I32 |
| uxsdl3 | GetTicksNS | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1235 | FUNCTION GetTicksNS() AS I64 |
| uxsdl3 | PerfCounter | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1238 | FUNCTION PerfCounter() AS I64 |
| uxsdl3 | PerfFrequency | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1241 | FUNCTION PerfFrequency() AS I64 |
| uxsdl3 | DelayNS | SUB | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1244 | SUB DelayNS(ns AS I64) |
| uxsdl3 | DelayPreciseNS | SUB | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1247 | SUB DelayPreciseNS(ns AS I64) |
| uxsdl3 | CurrentTimeNS | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1253 | FUNCTION CurrentTimeNS() AS I64 |
| uxsdl3 | DatePart | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1256 | FUNCTION DatePart(ns AS I64, localTime AS I32, which AS I32) AS I32 |
| uxsdl3 | DaysInMonth | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1260 | FUNCTION DaysInMonth(year AS I32, month AS I32) AS I32 |
| uxsdl3 | DayOfYear | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1263 | FUNCTION DayOfYear(year AS I32, month AS I32, day AS I32) AS I32 |
| uxsdl3 | BasePath | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1266 | FUNCTION BasePath() AS STRING |
| uxsdl3 | PrefPath | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1270 | FUNCTION PrefPath(org AS STRING, app AS STRING) AS STRING |
| uxsdl3 | CurrentDirectory | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1273 | FUNCTION CurrentDirectory() AS STRING |
| uxsdl3 | CreateDirectory | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1276 | FUNCTION CreateDirectory(path AS STRING) AS I32 |
| uxsdl3 | PathType | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1280 | FUNCTION PathType(path AS STRING) AS I32 |
| uxsdl3 | PathSize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1283 | FUNCTION PathSize(path AS STRING) AS I64 |
| uxsdl3 | PathModifyTime | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1287 | FUNCTION PathModifyTime(path AS STRING) AS I64 |
| uxsdl3 | RemovePath | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1291 | FUNCTION RemovePath(path AS STRING) AS I32 |
| uxsdl3 | RenamePath | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1294 | FUNCTION RenamePath(oldPath AS STRING, newPath AS STRING) AS I32 |
| uxsdl3 | CopyFile | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1297 | FUNCTION CopyFile(oldPath AS STRING, newPath AS STRING) AS I32 |
| uxsdl3 | ListDirectory | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1303 | FUNCTION ListDirectory(path AS STRING, pattern AS STRING) AS I32 |
| uxsdl3 | ListItem | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1306 | FUNCTION ListItem(index AS I32) AS STRING |
| uxsdl3 | CPUCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1309 | FUNCTION CPUCount() AS I32 |
| uxsdl3 | SystemRAMMB | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1312 | FUNCTION SystemRAMMB() AS I32 |
| uxsdl3 | CPUCacheLineSize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1315 | FUNCTION CPUCacheLineSize() AS I32 |
| uxsdl3 | CPUFeature | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1319 | FUNCTION CPUFeature(which AS I32) AS I32 |
| uxsdl3 | IsTablet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1322 | FUNCTION IsTablet() AS I32 |
| uxsdl3 | IsTV | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1325 | FUNCTION IsTV() AS I32 |
| uxsdl3 | PowerState | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1329 | FUNCTION PowerState() AS I32 |
| uxsdl3 | PowerSeconds | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1332 | FUNCTION PowerSeconds() AS I32 |
| uxsdl3 | PowerPercent | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1335 | FUNCTION PowerPercent() AS I32 |
| uxsdl3 | LocaleCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1338 | FUNCTION LocaleCount() AS I32 |
| uxsdl3 | LocaleLanguage | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1341 | FUNCTION LocaleLanguage(index AS I32) AS STRING |
| uxsdl3 | LocaleCountry | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1344 | FUNCTION LocaleCountry(index AS I32) AS STRING |
| uxsdl3 | TouchDeviceCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1347 | FUNCTION TouchDeviceCount() AS I32 |
| uxsdl3 | TouchDeviceIdAt | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1350 | FUNCTION TouchDeviceIdAt(index AS I32) AS I64 |
| uxsdl3 | TouchDeviceName | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1353 | FUNCTION TouchDeviceName(id AS I64) AS STRING |
| uxsdl3 | TouchDeviceType | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1357 | FUNCTION TouchDeviceType(id AS I64) AS I32 |
| uxsdl3 | TouchFingerCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1360 | FUNCTION TouchFingerCount(id AS I64) AS I32 |
| uxsdl3 | TouchFinger | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1364 | FUNCTION TouchFinger(id AS I64, index AS I32, which AS I32) AS F64 |
| uxsdl3 | JoystickNameForId | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1367 | FUNCTION JoystickNameForId(instanceId AS I32) AS STRING |
| uxsdl3 | GamepadNameForId | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1370 | FUNCTION GamepadNameForId(instanceId AS I32) AS STRING |
| uxsdl3 | JoystickVendorForId | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1373 | FUNCTION JoystickVendorForId(instanceId AS I32) AS I32 |
| uxsdl3 | JoystickProductForId | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1376 | FUNCTION JoystickProductForId(instanceId AS I32) AS I32 |
| uxsdl3 | JoystickTypeForId | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1380 | FUNCTION JoystickTypeForId(instanceId AS I32) AS I32 |
| uxsdl3 | JoystickInstanceId | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1383 | FUNCTION JoystickInstanceId(handle AS I32) AS I32 |
| uxsdl3 | JoystickVendor | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1386 | FUNCTION JoystickVendor(handle AS I32) AS I32 |
| uxsdl3 | JoystickProduct | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1389 | FUNCTION JoystickProduct(handle AS I32) AS I32 |
| uxsdl3 | JoystickType | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1392 | FUNCTION JoystickType(handle AS I32) AS I32 |
| uxsdl3 | JoystickGuid | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1396 | FUNCTION JoystickGuid(handle AS I32) AS STRING |
| uxsdl3 | JoystickPlayerIndex | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1399 | FUNCTION JoystickPlayerIndex(handle AS I32) AS I32 |
| uxsdl3 | JoystickSetPlayerIndex | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1402 | FUNCTION JoystickSetPlayerIndex(handle AS I32, index AS I32) AS I32 |
| uxsdl3 | JoystickRumble | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1405 | FUNCTION JoystickRumble(handle AS I32, low AS I32, high AS I32, ms AS I32) AS I32 |
| uxsdl3 | JoystickNumBalls | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1408 | FUNCTION JoystickNumBalls(handle AS I32) AS I32 |
| uxsdl3 | JoystickBall | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1412 | FUNCTION JoystickBall(handle AS I32, ballIndex AS I32, which AS I32) AS I32 |
| uxsdl3 | JoystickPowerState | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1416 | FUNCTION JoystickPowerState(handle AS I32) AS I32 |
| uxsdl3 | JoystickPowerPercent | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1419 | FUNCTION JoystickPowerPercent(handle AS I32) AS I32 |
| uxsdl3 | GamepadType | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1423 | FUNCTION GamepadType(handle AS I32) AS I32 |
| uxsdl3 | GamepadTypeName | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1426 | FUNCTION GamepadTypeName(kind AS I32) AS STRING |
| uxsdl3 | GamepadPlayerIndex | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1429 | FUNCTION GamepadPlayerIndex(handle AS I32) AS I32 |
| uxsdl3 | GamepadSetPlayerIndex | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1432 | FUNCTION GamepadSetPlayerIndex(handle AS I32, index AS I32) AS I32 |
| uxsdl3 | GamepadSetLED | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1435 | FUNCTION GamepadSetLED(handle AS I32, r AS I32, g AS I32, b AS I32) AS I32 |
| uxsdl3 | GamepadPowerState | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1438 | FUNCTION GamepadPowerState(handle AS I32) AS I32 |
| uxsdl3 | GamepadPowerPercent | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1441 | FUNCTION GamepadPowerPercent(handle AS I32) AS I32 |
| uxsdl3 | GamepadRumbleTriggers | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1444 | FUNCTION GamepadRumbleTriggers(handle AS I32, left AS I32, right AS I32, ms AS I32) AS I32 |
| uxsdl3 | GamepadHasSensor | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1448 | FUNCTION GamepadHasSensor(handle AS I32, kind AS I32) AS I32 |
| uxsdl3 | GamepadSetSensorEnabled | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1451 | FUNCTION GamepadSetSensorEnabled(handle AS I32, kind AS I32, enabled AS I32) AS I32 |
| uxsdl3 | GamepadSensorEnabled | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1454 | FUNCTION GamepadSensorEnabled(handle AS I32, kind AS I32) AS I32 |
| uxsdl3 | GamepadSensor | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1458 | FUNCTION GamepadSensor(handle AS I32, kind AS I32, index AS I32) AS F64 |
| uxsdl3 | GamepadMapping | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1461 | FUNCTION GamepadMapping(handle AS I32) AS STRING |
| uxsdl3 | AddGamepadMapping | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1465 | FUNCTION AddGamepadMapping(mapping AS STRING) AS I32 |
| uxsdl3 | GamepadButtonName | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1468 | FUNCTION GamepadButtonName(button AS I32) AS STRING |
| uxsdl3 | GamepadAxisName | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1471 | FUNCTION GamepadAxisName(axis AS I32) AS STRING |
| uxsdl3 | GamepadButtonFromName | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1475 | FUNCTION GamepadButtonFromName(name AS STRING) AS I32 |
| uxsdl3 | GamepadAxisFromName | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1478 | FUNCTION GamepadAxisFromName(name AS STRING) AS I32 |
| uxsdl3 | GamepadButtonLabel | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1482 | FUNCTION GamepadButtonLabel(handle AS I32, button AS I32) AS I32 |
| uxsdl3 | GamepadAxisDeadZone | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1487 | FUNCTION GamepadAxisDeadZone(handle AS I32, axis AS I32, deadZone AS F64) AS F64 |
| uxsdl3 | PackRGBA | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1494 | FUNCTION PackRGBA(r AS I32, g AS I32, b AS I32, a AS I32) AS U32 |
| uxsdl3 | UnpackR | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1502 | FUNCTION UnpackR(rgba AS U32) AS I32 |
| uxsdl3 | UnpackG | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1507 | FUNCTION UnpackG(rgba AS U32) AS I32 |
| uxsdl3 | UnpackB | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1512 | FUNCTION UnpackB(rgba AS U32) AS I32 |
| uxsdl3 | UnpackA | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1517 | FUNCTION UnpackA(rgba AS U32) AS I32 |
| uxsdl3 | HasWindowFlag | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1523 | FUNCTION HasWindowFlag(winHandle AS I64, flag AS I64) AS I32 |
| uxsdl3 | GetDisplayWidth | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1527 | FUNCTION GetDisplayWidth(displayId AS I32) AS I32 |
| uxsdl3 | GetDisplayHeight | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1530 | FUNCTION GetDisplayHeight(displayId AS I32) AS I32 |
| uxsdl3 | GetWindowX | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1533 | FUNCTION GetWindowX(winHandle AS I64) AS I32 |
| uxsdl3 | GetWindowY | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1536 | FUNCTION GetWindowY(winHandle AS I64) AS I32 |
| uxsdl3 | GetWindowPixelWidth | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1539 | FUNCTION GetWindowPixelWidth(winHandle AS I64) AS I32 |
| uxsdl3 | GetWindowPixelHeight | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1542 | FUNCTION GetWindowPixelHeight(winHandle AS I64) AS I32 |
| uxsdl3 | RenderOutputWidth | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1545 | FUNCTION RenderOutputWidth(rendererHandle AS I64) AS I32 |
| uxsdl3 | RenderOutputHeight | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1548 | FUNCTION RenderOutputHeight(rendererHandle AS I64) AS I32 |
| uxsdl3 | SetRenderDrawColorRGBA | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsdl3/uxsdl3.bas:1552 | FUNCTION SetRenderDrawColorRGBA(rendererHandle AS I64, rgba AS U32) AS I32 |
| uxsqlite | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite.bas:7 | FUNCTION Version() AS STRING |
| uxsqlite | Open | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite.bas:11 | FUNCTION Open(path AS STRING) AS U64 |
| uxsqlite | OpenMemory | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite.bas:15 | FUNCTION OpenMemory() AS U64 |
| uxsqlite | Close | SUB | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite.bas:19 | SUB Close(db AS U64) |
| uxsqlite | Exec | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite.bas:23 | FUNCTION Exec(db AS U64, sql AS STRING) AS I32 |
| uxsqlite | Prepare | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite.bas:27 | FUNCTION Prepare(db AS U64, sql AS STRING) AS U64 |
| uxsqlite | Finalize | SUB | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite.bas:31 | SUB Finalize(stmt AS U64) |
| uxsqlite | BindI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite.bas:35 | FUNCTION BindI64(stmt AS U64, index1 AS I32, value AS I64) AS I32 |
| uxsqlite | BindF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite.bas:39 | FUNCTION BindF64(stmt AS U64, index1 AS I32, value AS F64) AS I32 |
| uxsqlite | BindText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite.bas:43 | FUNCTION BindText(stmt AS U64, index1 AS I32, value AS STRING) AS I32 |
| uxsqlite | Step | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite.bas:47 | FUNCTION Step(stmt AS U64) AS I32 |
| uxsqlite | Reset | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite.bas:51 | FUNCTION Reset(stmt AS U64) AS I32 |
| uxsqlite | ColumnCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite.bas:55 | FUNCTION ColumnCount(stmt AS U64) AS I32 |
| uxsqlite | ColumnType | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite.bas:59 | FUNCTION ColumnType(stmt AS U64, column0 AS I32) AS I32 |
| uxsqlite | ColumnI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite.bas:63 | FUNCTION ColumnI64(stmt AS U64, column0 AS I32) AS I64 |
| uxsqlite | ColumnF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite.bas:67 | FUNCTION ColumnF64(stmt AS U64, column0 AS I32) AS F64 |
| uxsqlite | ColumnText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite.bas:71 | FUNCTION ColumnText(stmt AS U64, column0 AS I32) AS STRING |
| uxsqlite | LastInsertRowId | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite.bas:75 | FUNCTION LastInsertRowId(db AS U64) AS I64 |
| uxsqlite | Changes | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite.bas:79 | FUNCTION Changes(db AS U64) AS I32 |
| uxsqlite | ErrorText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite.bas:83 | FUNCTION ErrorText(db AS U64) AS STRING |
| uxsqlite | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite_easy.bas:7 | FUNCTION Version() AS STRING |
| uxsqlite | Open | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite_easy.bas:11 | FUNCTION Open(path AS STRING) AS U64 |
| uxsqlite | OpenMemory | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite_easy.bas:15 | FUNCTION OpenMemory() AS U64 |
| uxsqlite | Close | SUB | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite_easy.bas:19 | SUB Close(db AS U64) |
| uxsqlite | Exec | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite_easy.bas:23 | FUNCTION Exec(db AS U64, sql AS STRING) AS I32 |
| uxsqlite | Prepare | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite_easy.bas:27 | FUNCTION Prepare(db AS U64, sql AS STRING) AS U64 |
| uxsqlite | Finalize | SUB | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite_easy.bas:31 | SUB Finalize(stmt AS U64) |
| uxsqlite | BindI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite_easy.bas:35 | FUNCTION BindI64(stmt AS U64, index1 AS I32, value AS I64) AS I32 |
| uxsqlite | BindF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite_easy.bas:39 | FUNCTION BindF64(stmt AS U64, index1 AS I32, value AS F64) AS I32 |
| uxsqlite | BindText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite_easy.bas:43 | FUNCTION BindText(stmt AS U64, index1 AS I32, value AS STRING) AS I32 |
| uxsqlite | Step | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite_easy.bas:47 | FUNCTION Step(stmt AS U64) AS I32 |
| uxsqlite | Reset | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite_easy.bas:51 | FUNCTION Reset(stmt AS U64) AS I32 |
| uxsqlite | ColumnCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite_easy.bas:55 | FUNCTION ColumnCount(stmt AS U64) AS I32 |
| uxsqlite | ColumnType | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite_easy.bas:59 | FUNCTION ColumnType(stmt AS U64, column0 AS I32) AS I32 |
| uxsqlite | ColumnI64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite_easy.bas:63 | FUNCTION ColumnI64(stmt AS U64, column0 AS I32) AS I64 |
| uxsqlite | ColumnF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite_easy.bas:67 | FUNCTION ColumnF64(stmt AS U64, column0 AS I32) AS F64 |
| uxsqlite | ColumnText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite_easy.bas:71 | FUNCTION ColumnText(stmt AS U64, column0 AS I32) AS STRING |
| uxsqlite | LastInsertRowId | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite_easy.bas:75 | FUNCTION LastInsertRowId(db AS U64) AS I64 |
| uxsqlite | Changes | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite_easy.bas:79 | FUNCTION Changes(db AS U64) AS I32 |
| uxsqlite | ErrorText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsqlite/uxsqlite_easy.bas:83 | FUNCTION ErrorText(db AS U64) AS STRING |
| uxstats | UXSTATS_Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats.bas:15 | FUNCTION UXSTATS_Version() AS I32 |
| uxstats | UXSTATS_VecCreate | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats.bas:21 | FUNCTION UXSTATS_VecCreate(capacity AS I32) AS U64 |
| uxstats | UXSTATS_VecFree | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats.bas:27 | FUNCTION UXSTATS_VecFree(h AS U64) AS I32 |
| uxstats | UXSTATS_VecClear | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats.bas:32 | FUNCTION UXSTATS_VecClear(h AS U64) AS I32 |
| uxstats | UXSTATS_VecCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats.bas:37 | FUNCTION UXSTATS_VecCount(h AS U64) AS I32 |
| uxstats | UXSTATS_VecCapacity | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats.bas:43 | FUNCTION UXSTATS_VecCapacity(h AS U64) AS I32 |
| uxstats | UXSTATS_VecPush | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats.bas:49 | FUNCTION UXSTATS_VecPush(h AS U64, value AS F64) AS I32 |
| uxstats | UXSTATS_VecSet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats.bas:55 | FUNCTION UXSTATS_VecSet(h AS U64, index AS I32, value AS F64) AS I32 |
| uxstats | UXSTATS_VecGet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats.bas:61 | FUNCTION UXSTATS_VecGet(h AS U64, index AS I32) AS F64 |
| uxstats | UXSTATS_Sum | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats.bas:67 | FUNCTION UXSTATS_Sum(h AS U64) AS F64 |
| uxstats | UXSTATS_Mean | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats.bas:73 | FUNCTION UXSTATS_Mean(h AS U64) AS F64 |
| uxstats | UXSTATS_Min | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats.bas:79 | FUNCTION UXSTATS_Min(h AS U64) AS F64 |
| uxstats | UXSTATS_Max | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats.bas:85 | FUNCTION UXSTATS_Max(h AS U64) AS F64 |
| uxstats | UXSTATS_Range | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats.bas:91 | FUNCTION UXSTATS_Range(h AS U64) AS F64 |
| uxstats | UXSTATS_VariancePop | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats.bas:97 | FUNCTION UXSTATS_VariancePop(h AS U64) AS F64 |
| uxstats | UXSTATS_VarianceSamp | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats.bas:103 | FUNCTION UXSTATS_VarianceSamp(h AS U64) AS F64 |
| uxstats | UXSTATS_StdDevPop | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats.bas:109 | FUNCTION UXSTATS_StdDevPop(h AS U64) AS F64 |
| uxstats | UXSTATS_StdDevSamp | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats.bas:115 | FUNCTION UXSTATS_StdDevSamp(h AS U64) AS F64 |
| uxstats | UXSTATS_Median | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats.bas:121 | FUNCTION UXSTATS_Median(h AS U64) AS F64 |
| uxstats | UXSTATS_Percentile | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats.bas:127 | FUNCTION UXSTATS_Percentile(h AS U64, p AS F64) AS F64 |
| uxstats | UXSTATS_CovarianceSamp | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats.bas:133 | FUNCTION UXSTATS_CovarianceSamp(x AS U64, y AS U64) AS F64 |
| uxstats | UXSTATS_Correlation | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats.bas:139 | FUNCTION UXSTATS_Correlation(x AS U64, y AS U64) AS F64 |
| uxstats | UXSTATS_RegressionSlope | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats.bas:145 | FUNCTION UXSTATS_RegressionSlope(x AS U64, y AS U64) AS F64 |
| uxstats | UXSTATS_RegressionIntercept | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats.bas:151 | FUNCTION UXSTATS_RegressionIntercept(x AS U64, y AS U64) AS F64 |
| uxstats | UXSTATS_RegressionR2 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats.bas:157 | FUNCTION UXSTATS_RegressionR2(x AS U64, y AS U64) AS F64 |
| uxstats | UXSTATS_RawMeanF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats.bas:164 | FUNCTION UXSTATS_RawMeanF64(dataPtr AS U64, count AS I32) AS F64 |
| uxstats | UXSTATS_RawStdDevSampF64 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats.bas:170 | FUNCTION UXSTATS_RawStdDevSampF64(dataPtr AS U64, count AS I32) AS F64 |
| uxstats | UXSTATS2_Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:15 | FUNCTION UXSTATS2_Version() AS I32 |
| uxstats | UXSTATS2_VecCreate | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:21 | FUNCTION UXSTATS2_VecCreate(capacity AS I32) AS U64 |
| uxstats | UXSTATS2_VecFree | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:27 | FUNCTION UXSTATS2_VecFree(h AS U64) AS I32 |
| uxstats | UXSTATS2_VecPush | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:32 | FUNCTION UXSTATS2_VecPush(h AS U64, value AS F64) AS I32 |
| uxstats | UXSTATS2_VecSet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:38 | FUNCTION UXSTATS2_VecSet(h AS U64, index AS I32, value AS F64) AS I32 |
| uxstats | UXSTATS2_VecGet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:44 | FUNCTION UXSTATS2_VecGet(h AS U64, index AS I32) AS F64 |
| uxstats | UXSTATS2_VecCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:50 | FUNCTION UXSTATS2_VecCount(h AS U64) AS I32 |
| uxstats | UXSTATS2_NormalCDF | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:57 | FUNCTION UXSTATS2_NormalCDF(z AS F64) AS F64 |
| uxstats | UXSTATS2_NormalP2 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:63 | FUNCTION UXSTATS2_NormalP2(z AS F64) AS F64 |
| uxstats | UXSTATS2_TP2 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:69 | FUNCTION UXSTATS2_TP2(t AS F64, df AS F64) AS F64 |
| uxstats | UXSTATS2_ChiSquareP | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:75 | FUNCTION UXSTATS2_ChiSquareP(stat AS F64, df AS F64) AS F64 |
| uxstats | UXSTATS2_FP | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:81 | FUNCTION UXSTATS2_FP(stat AS F64, df1 AS F64, df2 AS F64) AS F64 |
| uxstats | UXSTATS2_OneSampleTStat | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:88 | FUNCTION UXSTATS2_OneSampleTStat(x AS U64, mu0 AS F64) AS F64 |
| uxstats | UXSTATS2_OneSampleTP | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:94 | FUNCTION UXSTATS2_OneSampleTP(x AS U64, mu0 AS F64) AS F64 |
| uxstats | UXSTATS2_WelchTStat | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:100 | FUNCTION UXSTATS2_WelchTStat(x AS U64, y AS U64) AS F64 |
| uxstats | UXSTATS2_WelchTP | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:106 | FUNCTION UXSTATS2_WelchTP(x AS U64, y AS U64) AS F64 |
| uxstats | UXSTATS2_PooledTStat | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:112 | FUNCTION UXSTATS2_PooledTStat(x AS U64, y AS U64) AS F64 |
| uxstats | UXSTATS2_PooledTP | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:118 | FUNCTION UXSTATS2_PooledTP(x AS U64, y AS U64) AS F64 |
| uxstats | UXSTATS2_PairedTStat | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:124 | FUNCTION UXSTATS2_PairedTStat(before AS U64, after AS U64) AS F64 |
| uxstats | UXSTATS2_PairedTP | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:130 | FUNCTION UXSTATS2_PairedTP(before AS U64, after AS U64) AS F64 |
| uxstats | UXSTATS2_OneSampleZStat | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:137 | FUNCTION UXSTATS2_OneSampleZStat(x AS U64, mu0 AS F64, sigma AS F64) AS F64 |
| uxstats | UXSTATS2_OneSampleZP | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:143 | FUNCTION UXSTATS2_OneSampleZP(x AS U64, mu0 AS F64, sigma AS F64) AS F64 |
| uxstats | UXSTATS2_TwoSampleZStat | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:149 | FUNCTION UXSTATS2_TwoSampleZStat(x AS U64, y AS U64, sigmaX AS F64, sigmaY AS F64) AS F64 |
| uxstats | UXSTATS2_TwoSampleZP | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:155 | FUNCTION UXSTATS2_TwoSampleZP(x AS U64, y AS U64, sigmaX AS F64, sigmaY AS F64) AS F64 |
| uxstats | UXSTATS2_OnePropZStat | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:161 | FUNCTION UXSTATS2_OnePropZStat(successes AS I32, n AS I32, p0 AS F64) AS F64 |
| uxstats | UXSTATS2_OnePropZP | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:167 | FUNCTION UXSTATS2_OnePropZP(successes AS I32, n AS I32, p0 AS F64) AS F64 |
| uxstats | UXSTATS2_TwoPropZStat | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:173 | FUNCTION UXSTATS2_TwoPropZStat(s1 AS I32, n1 AS I32, s2 AS I32, n2 AS I32) AS F64 |
| uxstats | UXSTATS2_TwoPropZP | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:179 | FUNCTION UXSTATS2_TwoPropZP(s1 AS I32, n1 AS I32, s2 AS I32, n2 AS I32) AS F64 |
| uxstats | UXSTATS2_FVarianceStat | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:186 | FUNCTION UXSTATS2_FVarianceStat(x AS U64, y AS U64) AS F64 |
| uxstats | UXSTATS2_FVarianceP | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:192 | FUNCTION UXSTATS2_FVarianceP(x AS U64, y AS U64) AS F64 |
| uxstats | UXSTATS2_ChiSquareGOFStat | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:198 | FUNCTION UXSTATS2_ChiSquareGOFStat(obs AS U64, expected AS U64) AS F64 |
| uxstats | UXSTATS2_ChiSquareGOFP | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:204 | FUNCTION UXSTATS2_ChiSquareGOFP(obs AS U64, expected AS U64) AS F64 |
| uxstats | UXSTATS2_ChiSquare2x2Stat | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:210 | FUNCTION UXSTATS2_ChiSquare2x2Stat(a AS F64, b AS F64, c AS F64, d AS F64) AS F64 |
| uxstats | UXSTATS2_ChiSquare2x2P | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:216 | FUNCTION UXSTATS2_ChiSquare2x2P(a AS F64, b AS F64, c AS F64, d AS F64) AS F64 |
| uxstats | UXSTATS2_AnovaOneWayF | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:222 | FUNCTION UXSTATS2_AnovaOneWayF(values AS U64, groups AS U64) AS F64 |
| uxstats | UXSTATS2_AnovaOneWayP | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:228 | FUNCTION UXSTATS2_AnovaOneWayP(values AS U64, groups AS U64) AS F64 |
| uxstats | UXSTATS2_PosthocBonferroniTP | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:234 | FUNCTION UXSTATS2_PosthocBonferroniTP(values AS U64, groups AS U64, g1 AS F64, g2 AS F64, comparisons AS I32) AS F64 |
| uxstats | UXSTATS2_PosthocTukeyQ | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:240 | FUNCTION UXSTATS2_PosthocTukeyQ(values AS U64, groups AS U64, g1 AS F64, g2 AS F64) AS F64 |
| uxstats | UXSTATS2_PosthocScheffeF | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:246 | FUNCTION UXSTATS2_PosthocScheffeF(values AS U64, groups AS U64, g1 AS F64, g2 AS F64) AS F64 |
| uxstats | UXSTATS2_CovarianceSamp | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:253 | FUNCTION UXSTATS2_CovarianceSamp(x AS U64, y AS U64) AS F64 |
| uxstats | UXSTATS2_Correlation | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:259 | FUNCTION UXSTATS2_Correlation(x AS U64, y AS U64) AS F64 |
| uxstats | UXSTATS2_RegressionSlope | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:265 | FUNCTION UXSTATS2_RegressionSlope(x AS U64, y AS U64) AS F64 |
| uxstats | UXSTATS2_RegressionIntercept | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:271 | FUNCTION UXSTATS2_RegressionIntercept(x AS U64, y AS U64) AS F64 |
| uxstats | UXSTATS2_RegressionR2 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:277 | FUNCTION UXSTATS2_RegressionR2(x AS U64, y AS U64) AS F64 |
| uxstats | UXSTATS2_RegressionF | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:283 | FUNCTION UXSTATS2_RegressionF(x AS U64, y AS U64) AS F64 |
| uxstats | UXSTATS2_RegressionFP | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:289 | FUNCTION UXSTATS2_RegressionFP(x AS U64, y AS U64) AS F64 |
| uxstats | UXSTATS2_VIFPair | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:295 | FUNCTION UXSTATS2_VIFPair(x AS U64, y AS U64) AS F64 |
| uxstats | UXSTATS2_DurbinWatson | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:301 | FUNCTION UXSTATS2_DurbinWatson(resid AS U64) AS F64 |
| uxstats | UXSTATS2_BreuschGodfreyLM | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:307 | FUNCTION UXSTATS2_BreuschGodfreyLM(resid AS U64, lags AS I32) AS F64 |
| uxstats | UXSTATS2_BreuschGodfreyP | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:313 | FUNCTION UXSTATS2_BreuschGodfreyP(resid AS U64, lags AS I32) AS F64 |
| uxstats | UXSTATS2_ADFStat | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:319 | FUNCTION UXSTATS2_ADFStat(y AS U64) AS F64 |
| uxstats | UXSTATS2_ADFP | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:325 | FUNCTION UXSTATS2_ADFP(y AS U64) AS F64 |
| uxstats | UXSTATS2_AncovaBinaryF | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:331 | FUNCTION UXSTATS2_AncovaBinaryF(y AS U64, covar AS U64, groups AS U64, g1 AS F64, g2 AS F64) AS F64 |
| uxstats | UXSTATS2_AncovaBinaryP | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:337 | FUNCTION UXSTATS2_AncovaBinaryP(y AS U64, covar AS U64, groups AS U64, g1 AS F64, g2 AS F64) AS F64 |
| uxstats | UXSTATS2_HotellingT2_2D | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:343 | FUNCTION UXSTATS2_HotellingT2_2D(x1 AS U64, x2 AS U64, groups AS U64, g1 AS F64, g2 AS F64) AS F64 |
| uxstats | UXSTATS2_HotellingP_2D | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxstats/uxstats2.bas:349 | FUNCTION UXSTATS2_HotellingP_2D(x1 AS U64, x2 AS U64, groups AS U64, g1 AS F64, g2 AS F64) AS F64 |
| uxsystem | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsystem/uxsystem.bas:6 | FUNCTION Version() AS STRING |
| uxsystem | ComputerName | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsystem/uxsystem.bas:10 | FUNCTION ComputerName() AS STRING |
| uxsystem | UserName | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsystem/uxsystem.bas:14 | FUNCTION UserName() AS STRING |
| uxsystem | WindowsDirectory | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsystem/uxsystem.bas:18 | FUNCTION WindowsDirectory() AS STRING |
| uxsystem | SystemDirectory | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsystem/uxsystem.bas:22 | FUNCTION SystemDirectory() AS STRING |
| uxsystem | TempDirectory | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsystem/uxsystem.bas:26 | FUNCTION TempDirectory() AS STRING |
| uxsystem | CurrentDirectory | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsystem/uxsystem.bas:30 | FUNCTION CurrentDirectory() AS STRING |
| uxsystem | SetCurrentDirectory | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsystem/uxsystem.bas:34 | FUNCTION SetCurrentDirectory(path AS STRING) AS I32 |
| uxsystem | ExecutablePath | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsystem/uxsystem.bas:38 | FUNCTION ExecutablePath() AS STRING |
| uxsystem | EnvironmentGet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsystem/uxsystem.bas:42 | FUNCTION EnvironmentGet(name AS STRING) AS STRING |
| uxsystem | EnvironmentSet | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsystem/uxsystem.bas:46 | FUNCTION EnvironmentSet(name AS STRING,value AS STRING) AS I32 |
| uxsystem | EnvironmentDelete | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsystem/uxsystem.bas:50 | FUNCTION EnvironmentDelete(name AS STRING) AS I32 |
| uxsystem | CpuCount | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsystem/uxsystem.bas:54 | FUNCTION CpuCount() AS I32 |
| uxsystem | Architecture | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsystem/uxsystem.bas:58 | FUNCTION Architecture() AS I32 |
| uxsystem | MemoryTotal | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsystem/uxsystem.bas:62 | FUNCTION MemoryTotal() AS U64 |
| uxsystem | MemoryAvailable | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsystem/uxsystem.bas:66 | FUNCTION MemoryAvailable() AS U64 |
| uxsystem | MemoryLoadPercent | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsystem/uxsystem.bas:70 | FUNCTION MemoryLoadPercent() AS I32 |
| uxsystem | Is64Bit | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsystem/uxsystem.bas:74 | FUNCTION Is64Bit() AS I32 |
| uxsystem | IsAdministrator | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsystem/uxsystem.bas:78 | FUNCTION IsAdministrator() AS I32 |
| uxsystem | ProcessId | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsystem/uxsystem.bas:82 | FUNCTION ProcessId() AS U32 |
| uxsystem | ThreadId | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsystem/uxsystem.bas:86 | FUNCTION ThreadId() AS U32 |
| uxsystem | TickCountMs | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsystem/uxsystem.bas:90 | FUNCTION TickCountMs() AS U64 |
| uxsystem | ScreenWidth | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsystem/uxsystem.bas:94 | FUNCTION ScreenWidth() AS I32 |
| uxsystem | ScreenHeight | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsystem/uxsystem.bas:98 | FUNCTION ScreenHeight() AS I32 |
| uxsystem | ErrorText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxsystem/uxsystem.bas:102 | FUNCTION ErrorText() AS STRING |
| uxtensor | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:12 | FUNCTION Version() AS I32 |
| uxtensor | Backend | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:16 | FUNCTION Backend() AS STRING |
| uxtensor | Create1D | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:20 | FUNCTION Create1D(n AS I64) AS U64 |
| uxtensor | Create2D | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:24 | FUNCTION Create2D(rows AS I64, cols AS I64) AS U64 |
| uxtensor | Create3D | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:28 | FUNCTION Create3D(a AS I64, b AS I64, c AS I64) AS U64 |
| uxtensor | Create4D | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:32 | FUNCTION Create4D(a AS I64, b AS I64, c AS I64, d AS I64) AS U64 |
| uxtensor | Free | SUB | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:36 | SUB Free(t AS U64) |
| uxtensor | Clone | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:40 | FUNCTION Clone(t AS U64) AS U64 |
| uxtensor | SliceAxis0 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:44 | FUNCTION SliceAxis0(t AS U64, start AS I64, count AS I64) AS U64 |
| uxtensor | DType | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:48 | FUNCTION DType(t AS U64) AS I32 |
| uxtensor | NDim | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:52 | FUNCTION NDim(t AS U64) AS I32 |
| uxtensor | Dim | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:56 | FUNCTION Dim(t AS U64, axis AS I32) AS I64 |
| uxtensor | Stride | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:60 | FUNCTION Stride(t AS U64, axis AS I32) AS I64 |
| uxtensor | Size | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:64 | FUNCTION Size(t AS U64) AS I64 |
| uxtensor | ElemSize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:68 | FUNCTION ElemSize(t AS U64) AS I64 |
| uxtensor | DataPtr | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:72 | FUNCTION DataPtr(t AS U64) AS U64 |
| uxtensor | Fill | SUB | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:76 | SUB Fill(t AS U64, value AS F64) |
| uxtensor | Zero | SUB | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:80 | SUB Zero(t AS U64) |
| uxtensor | GetFlat | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:84 | FUNCTION GetFlat(t AS U64, index AS I64) AS F64 |
| uxtensor | SetFlat | SUB | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:88 | SUB SetFlat(t AS U64, index AS I64, value AS F64) |
| uxtensor | Get2D | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:92 | FUNCTION Get2D(t AS U64, r AS I64, c AS I64) AS F64 |
| uxtensor | Set2D | SUB | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:96 | SUB Set2D(t AS U64, r AS I64, c AS I64, value AS F64) |
| uxtensor | Get3D | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:100 | FUNCTION Get3D(t AS U64, a AS I64, b AS I64, c AS I64) AS F64 |
| uxtensor | Set3D | SUB | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:104 | SUB Set3D(t AS U64, a AS I64, b AS I64, c AS I64, value AS F64) |
| uxtensor | Get4D | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:108 | FUNCTION Get4D(t AS U64, a AS I64, b AS I64, c AS I64, d AS I64) AS F64 |
| uxtensor | Set4D | SUB | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:112 | SUB Set4D(t AS U64, a AS I64, b AS I64, c AS I64, d AS I64, value AS F64) |
| uxtensor | Add | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:116 | FUNCTION Add(a AS U64, b AS U64) AS U64 |
| uxtensor | Subtract | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:120 | FUNCTION Subtract(a AS U64, b AS U64) AS U64 |
| uxtensor | Multiply | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:124 | FUNCTION Multiply(a AS U64, b AS U64) AS U64 |
| uxtensor | Divide | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:128 | FUNCTION Divide(a AS U64, b AS U64) AS U64 |
| uxtensor | Scale | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:132 | FUNCTION Scale(a AS U64, scalar AS F64) AS U64 |
| uxtensor | Sum | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:136 | FUNCTION Sum(a AS U64) AS F64 |
| uxtensor | Mean | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:140 | FUNCTION Mean(a AS U64) AS F64 |
| uxtensor | Dot | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:144 | FUNCTION Dot(a AS U64, b AS U64) AS F64 |
| uxtensor | Norm2 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:148 | FUNCTION Norm2(a AS U64) AS F64 |
| uxtensor | MatMul | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:152 | FUNCTION MatMul(a AS U64, b AS U64) AS U64 |
| uxtensor | MatVec | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:156 | FUNCTION MatVec(a AS U64, x AS U64) AS U64 |
| uxtensor | Transpose2D | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxtensor/uxtensor.bas:160 | FUNCTION Transpose2D(a AS U64) AS U64 |
| uxterminal | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxterminal/uxterminal.bas:2 | FUNCTION Version() AS I32 |
| uxterminal | EnableAnsi | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxterminal/uxterminal.bas:5 | FUNCTION EnableAnsi() AS I32 |
| uxterminal | Clear | SUB | H | H | H | H | H | H | H | U | libsx/uxterminal/uxterminal.bas:8 | SUB Clear() |
| uxterminal | HideCursor | SUB | H | H | H | H | H | H | H | U | libsx/uxterminal/uxterminal.bas:11 | SUB HideCursor() |
| uxterminal | ShowCursor | SUB | H | H | H | H | H | H | H | U | libsx/uxterminal/uxterminal.bas:14 | SUB ShowCursor() |
| uxterminal | SetScroll | SUB | H | H | H | H | H | H | H | U | libsx/uxterminal/uxterminal.bas:17 | SUB SetScroll(x AS I32, y AS I32) |
| uxterminal | DrawText | SUB | H | H | H | H | H | H | H | U | libsx/uxterminal/uxterminal.bas:20 | SUB DrawText(x AS I32, y AS I32, fg AS I32, bg AS I32, text AS STRING) |
| uxterminal | DrawSprite | SUB | H | H | H | H | H | H | H | U | libsx/uxterminal/uxterminal.bas:23 | SUB DrawSprite(x AS I32, y AS I32, fg AS I32, bg AS I32, sprite AS STRING) |
| uxterminal | RectCollision | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxterminal/uxterminal.bas:26 | FUNCTION RectCollision(ax AS I32, ay AS I32, aw AS I32, ah AS I32, bx AS I32, by AS I32, bw AS I32, bh AS I32) AS I32 |
| uxterminal | GetWidth | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxterminal/uxterminal.bas:29 | FUNCTION GetWidth() AS I32 |
| uxterminal | GetHeight | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxterminal/uxterminal.bas:32 | FUNCTION GetHeight() AS I32 |
| uxterminal | KeyHit | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxterminal/uxterminal.bas:35 | FUNCTION KeyHit() AS I32 |
| uxterminal | GetKey | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxterminal/uxterminal.bas:38 | FUNCTION GetKey() AS I32 |
| uxterminal | DrawCell | SUB | H | H | H | H | H | H | H | U | libsx/uxterminal/uxterminal.bas:41 | SUB DrawCell(x AS I32, y AS I32, fg AS I32, bg AS I32, ch AS I32) |
| uxterminal | DrawHLine | SUB | H | H | H | H | H | H | H | U | libsx/uxterminal/uxterminal.bas:44 | SUB DrawHLine(x AS I32, y AS I32, length AS I32, ch AS I32, fg AS I32, bg AS I32) |
| uxterminal | DrawVLine | SUB | H | H | H | H | H | H | H | U | libsx/uxterminal/uxterminal.bas:47 | SUB DrawVLine(x AS I32, y AS I32, length AS I32, ch AS I32, fg AS I32, bg AS I32) |
| uxterminal | DrawBox | SUB | H | H | H | H | H | H | H | U | libsx/uxterminal/uxterminal.bas:50 | SUB DrawBox(x AS I32, y AS I32, w AS I32, h AS I32, fg AS I32, bg AS I32) |
| uxuuid | Version | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxuuid/uxuuid.bas:6 | FUNCTION Version() AS STRING |
| uxuuid | NewUuid | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxuuid/uxuuid.bas:10 | FUNCTION NewUuid() AS STRING |
| uxuuid | Nil | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxuuid/uxuuid.bas:14 | FUNCTION Nil() AS STRING |
| uxuuid | IsValid | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxuuid/uxuuid.bas:18 | FUNCTION IsValid(uuid AS STRING) AS I32 |
| uxuuid | Normalize | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxuuid/uxuuid.bas:22 | FUNCTION Normalize(uuid AS STRING) AS STRING |
| uxuuid | Equal | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxuuid/uxuuid.bas:26 | FUNCTION Equal(a AS STRING,b AS STRING) AS I32 |
| uxuuid | IsNil | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxuuid/uxuuid.bas:30 | FUNCTION IsNil(uuid AS STRING) AS I32 |
| uxuuid | WithoutBraces | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxuuid/uxuuid.bas:34 | FUNCTION WithoutBraces(uuid AS STRING) AS STRING |
| uxuuid | ErrorText | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxuuid/uxuuid.bas:38 | FUNCTION ErrorText() AS STRING |
| uxwasmrt | WasmRuntimeApiVersion | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxwasmrt/uxwasmrt.bas:1 | FUNCTION WasmRuntimeApiVersion() AS I32 |
| uxwasmrt | WasmProvider | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxwasmrt/uxwasmrt.bas:5 | FUNCTION WasmProvider() AS STRING |
| uxwasmrt | WasmRuntimeAvailable | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxwasmrt/uxwasmrt.bas:9 | FUNCTION WasmRuntimeAvailable() AS I32 |
| uxwasmrt | WasmRuntimePath | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxwasmrt/uxwasmrt.bas:13 | FUNCTION WasmRuntimePath() AS STRING |
| uxwasmrt | WasmValidateFile | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxwasmrt/uxwasmrt.bas:17 | FUNCTION WasmValidateFile(pathValue AS STRING) AS I32 |
| uxwasmrt | WasmOpenFile | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxwasmrt/uxwasmrt.bas:21 | FUNCTION WasmOpenFile(pathValue AS STRING) AS I32 |
| uxwasmrt | WasmClose | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxwasmrt/uxwasmrt.bas:25 | FUNCTION WasmClose(sessionHandle AS I32) AS I32 |
| uxwasmrt | WasmHasExport | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxwasmrt/uxwasmrt.bas:29 | FUNCTION WasmHasExport(sessionHandle AS I32, exportName AS STRING) AS I32 |
| uxwasmrt | WasmCallI32_0 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxwasmrt/uxwasmrt.bas:33 | FUNCTION WasmCallI32_0(sessionHandle AS I32, exportName AS STRING) AS I32 |
| uxwasmrt | WasmCallI32_1 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxwasmrt/uxwasmrt.bas:37 | FUNCTION WasmCallI32_1(sessionHandle AS I32, exportName AS STRING, a0 AS I32) AS I32 |
| uxwasmrt | WasmCallI32_2 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxwasmrt/uxwasmrt.bas:41 | FUNCTION WasmCallI32_2(sessionHandle AS I32, exportName AS STRING, a0 AS I32, a1 AS I32) AS I32 |
| uxwasmrt | WasmCallI32_3 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxwasmrt/uxwasmrt.bas:45 | FUNCTION WasmCallI32_3(sessionHandle AS I32, exportName AS STRING, a0 AS I32, a1 AS I32, a2 AS I32) AS I32 |
| uxwasmrt | WasmCallI32_4 | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxwasmrt/uxwasmrt.bas:49 | FUNCTION WasmCallI32_4(sessionHandle AS I32, exportName AS STRING, a0 AS I32, a1 AS I32, a2 AS I32, a3 AS I32) AS I32 |
| uxwasmrt | WasmLastOk | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxwasmrt/uxwasmrt.bas:53 | FUNCTION WasmLastOk(sessionHandle AS I32) AS I32 |
| uxwasmrt | WasmLastErrorCode | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxwasmrt/uxwasmrt.bas:57 | FUNCTION WasmLastErrorCode(sessionHandle AS I32) AS I32 |
| uxwasmrt | WasmLastError | FUNCTION | H | H | H | H | H | H | H | U | libsx/uxwasmrt/uxwasmrt.bas:61 | FUNCTION WasmLastError(sessionHandle AS I32) AS STRING |
