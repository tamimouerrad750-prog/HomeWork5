package crm;

import jakarta.xml.bind.annotation.XmlAccessType;
import jakarta.xml.bind.annotation.XmlAccessorType;
import jakarta.xml.bind.annotation.XmlAttribute;

/** Maps <product id="..." quantity="..."/> */
@XmlAccessorType(XmlAccessType.FIELD)   // JAXB reads and writes the fields directly
public class Product {

    @XmlAttribute(required = true)
    private String id;

    @XmlAttribute(required = true)
    private int quantity;

    public String getId() { return id; }

    public int getQuantity() { return quantity; }
}
