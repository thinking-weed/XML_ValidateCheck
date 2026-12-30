from lxml import etree

parser = etree.XMLParser(dtd_validation=True)

try:
    # ValidateCheck.pyから見た相対パスを第１引数に書く
    etree.parse(".\src\sample.xml", parser)
    print("DTD検証成功")
except etree.XMLSyntaxError as e:
    print("DTD検証失敗")
    print(e)
    
    #python ValidateCheck.pyまでの相対パス
    #現時点ではpython .\src\ValidateCheck.pyで実行
    