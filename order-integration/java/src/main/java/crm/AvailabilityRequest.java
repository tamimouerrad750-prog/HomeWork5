package crm;

import jakarta.xml.bind.annotation.XmlAccessType;
import jakarta.xml.bind.annotation.XmlAccessorType;
import jakarta.xml.bind.annotation.XmlElement;
import jakarta.xml.bind.annotation.XmlRootElement;
import java.util.ArrayList;
import java.util.List;

/** Maps the root element <availabilityRequest> */
@XmlRootElement(name = "availabilityRequest")
@XmlAccessorType(XmlAccessType.FIELD)
public class AvailabilityRequest {

    @XmlElement(name = "product")   // each <product> is added to this list
    private List<Product> products = new ArrayList<>();

    public List<Product> getProducts() { return products; }
}
