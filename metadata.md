Metadata aim to unify all non first-level domain objects, such as score, badges and recommendations. The idea is to avoid modifying the model for small additions or changes in the user stories. 

The most common attributes in metadata are ID, content, link. All of those and more are defined in the [MetadataUtils class] (https://gitlab.fhnw.ch/SMESEC/questionnaire-platform/blob/master/cysec_bridge/src/main/java/eu/smesec/bridge/md/MetadataUtils.java)

Some objects, such as company and question can hold 0 or multiple metadata.

To preserve type-safety, CySec defines a couples of annotation that you can use on your domain classes to support conversion from type to metadata and vice-versa.

![image](uploads/f58735087d00ad3a73d82d5280d7fee6/image.png)

For example, the Badge class uses the following annotations to mark the used properties of metadat:
```
@MdNamespace(MetadataUtils.MD_BADGES)
public class Badge {
  @MdId protected String clazz;
  @MvKey(MetadataUtils.MV_NAME)
  protected String name;
  @MvKey(MetadataUtils.MV_IMAGE)
  protected String imagePath;
  @MvKey(MetadataUtils.MV_DESCRIPTION)
```

And this is the serialized form in XML:
```
<metadata key="_cysec.badges.AnalogWarrior">
        <mvalue key="name">
            <stringValue xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xsi:nil="true"/>
        </mvalue>
        <mvalue key="link">
            <stringValue>app/coach.jsp?fqcn=lib-company&amp;question=company-q110</stringValue>
        </mvalue>
        <mvalue key="image">
            <stringValue>lib-company/eu.smesec.library.company.CompanyLib/assets/images/Company_13_Analog_Warrior_bronze.svg</stringValue>
        </mvalue>
        <mvalue key="description">
            <stringValue>Analog Warrior bronze</stringValue>
        </mvalue>
        <mvalue key="id">
            <stringValue>AnalogWarrior</stringValue>
        </mvalue>
        <mvalue key="class">
            <stringValue>Bronze</stringValue>
        </mvalue>
    </metadata>
```

The conversion methods automatically map the marked fields to the corresponding mvalues.

### Files
[Metadata-conversion.xml](uploads/959dbf1d7e2514b6efe04284ba39b77b/Metadata-conversion.xml)