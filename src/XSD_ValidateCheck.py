from lxml import etree

# XSDの読み込み
schema_doc = etree.parse(".\src\sample.xsd")
schema = etree.XMLSchema(schema_doc)

# XMLの読み込み
xml_doc = etree.parse(".\src\sample.xml")

# 妥当性検証
if schema.validate(xml_doc):
    print("XSD検証成功")
else:
    print("XSD検証失敗")
    print(schema.error_log)