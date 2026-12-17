"""R2 class and name resolution fixtures, shared with the original parity suites."""
from pathlib import Path

TESTS = Path(__file__).resolve().parent.parent
OOP = TESTS / "oop_parity"
CASES = {
    "ABSTRACT": ("class_flag_abstract_derived", "neg_class_flag_abstract_new"),
    "FINAL": ("class_flag_final_ok", "neg_class_flag_final_extend"),
    "SEALED": ("class_flag_sealed_ok", "neg_class_flag_sealed_extend"),
    "CLASS": ("constructor_inheritance_chain", "neg_unclosed_class"),
    "NEW": ("virtual_dispatch_new", "neg_new_args_too_few"),
    "DELETE": ("delete_order_chain3", "delete_interface_var", "neg_delete_field_not_object"),
    "DESTRUCTOR": ("delete_order_chain3", "neg_dtor_bare_virtual"),
    "CONSTRUCTOR": ("constructor_inheritance_chain", "super_ctor_args", "neg_new_args_too_few"),
    "SUPER": ("super_call", "super_ctor_args", "neg_super_ctor_arg_count"),
    "PROPERTY": ("property_typed", "neg_double_get"),
    "METHOD": ("private_inside", "neg_unclosed_method"),
    "STATIC": ("static_method_calls", "neg_static_uses_instance_field"),
    "PUBLIC": ("private_inside", "neg_public_trailing"),
    "PRIVATE": ("private_inside", "neg_private_outside"),
    "PROTECTED": ("protected_from_derived", "neg_protected_outside"),
    "VIRTUAL": ("virtual_dispatch_new", "super_call", "neg_virtual_no_method"),
    "OVERRIDE": ("super_call", "neg_override_no_base"),
    "MAGIC": ("magic_add_bare_call", "neg_magic_no_name"),
    "INTERFACE": ("interface_dispatch", "delete_interface_var", "neg_unclosed_interface"),
    "IMPLEMENTS": ("interface_dispatch", "neg_interface_arg_no_implements"),
    "MODULE": ("s531_modul_degisken", "neg_unclosed_module"),
    "USING": ("namespace_using_function", "neg_using_name"),
    "ALIAS": ("runtime_alias", "alias_forms", "neg_alias_as", "neg_alias_eq", "neg_alias_comment"),
}
for modifier in ("ABSTRACT", "FINAL", "SEALED"):
    CASES[modifier + " CLASS"] = CASES[modifier]

ERRORS = {
    "neg_double_get": ("CLASS B\nPUBLIC\nPROPERTY N AS I32 GET GET\nEND CLASS", "PROPERTY: duplicate GET accessor"),
    "neg_unclosed_class": ("CLASS B\nPUBLIC\nDIM n AS I32", "missing END CLASS"),
    "neg_unclosed_method": ("CLASS B\nMETHOD F() AS I32\nRETURN 1\nEND CLASS", "METHOD: missing END METHOD"),
    "neg_unclosed_interface": ("INTERFACE I\nMETHOD F() AS I32", "missing END INTERFACE"),
    "neg_unclosed_module": ("MODULE Demo\nPRINT 5", "missing END MODULE"),
    "neg_override_no_base": ("CLASS B\nOVERRIDE METHOD F() AS I32\nRETURN 1\nEND METHOD\nEND CLASS", "OVERRIDE requires base class"),
    "neg_virtual_no_method": ("CLASS B\nVIRTUAL\nEND CLASS", "METHOD keyword expected after modifier"),
    "neg_magic_no_name": ("CLASS B\nMAGIC\nEND CLASS", "METHOD: name expected"),
    "neg_public_trailing": ("CLASS B\nPUBLIC X\nEND CLASS", "PUBLIC: unexpected trailing tokens"),
    "neg_using_name": ("USING", "USING: qualified name expected"),
}
for key, text in (("as", "ALIAS Z AS"), ("eq", "ALIAS Z ="), ("comment", "ALIAS Z AS ' missing")):
    ERRORS["neg_alias_" + key] = (text, "ALIAS: alias name and target expected")

for name in ("neg_class_flag_abstract_new", "neg_class_flag_final_extend", "neg_new_args_too_few",
             "neg_delete_field_not_object", "neg_dtor_bare_virtual", "neg_super_ctor_arg_count",
             "neg_static_uses_instance_field", "neg_private_outside", "neg_protected_outside",
             "neg_interface_arg_no_implements"):
    lines = (OOP / "expected" / (name + ".contains.txt")).read_text(encoding="utf-8-sig").splitlines()
    messages = {line.split("=", 1)[1] for line in lines if line.strip()}
    if len(messages) != 1:
        raise ValueError(f"Expected a common diagnostic for {name}")
    ERRORS[name] = ((OOP / (name + ".uxb")).read_text(encoding="utf-8-sig"), messages.pop())
ERRORS["neg_class_flag_abstract_new"] = (ERRORS["neg_class_flag_abstract_new"][0], "NEW target class is ABSTRACT SHAPE")
source, diagnostic = ERRORS["neg_class_flag_final_extend"]
ERRORS["neg_class_flag_sealed_extend"] = (source.replace("FINAL CLASS", "SEALED CLASS"), diagnostic)


def fixtures():
    names = {name for tests in CASES.values() for name in tests} - ERRORS.keys()
    external = {
        "property_typed": ("compiler_consolidation", "3\n7\n"),
        "namespace_using_function": ("oop_remaining", "7\n30\n"),
        "runtime_alias": ("oop_codex1", "5\n"),
        "s531_modul_degisken": ("kv_kapanis", "5\n10\n5\n41\n"),
    }
    for name in sorted(names):
        if name in external:
            folder, expected = external[name]
            yield name, (TESTS / folder / (name + ".uxb")).read_bytes(), expected.encode()
        elif name == "alias_forms":
            yield name, b"ALIAS XVAL = 7\nALIAS YVAL 8\nPRINT XVAL + YVAL\n", b"15\n"
        else:
            original = "class_flag_sealed_ok" if name == "class_flag_final_ok" else name
            code = (OOP / (original + ".uxb")).read_bytes()
            if original != name:
                code = code.replace(b"SEALED CLASS", b"FINAL CLASS")
            yield name, code, (OOP / "expected" / (original + ".txt")).read_bytes()
