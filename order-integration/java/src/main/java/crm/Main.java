package crm;

import jakarta.xml.bind.JAXBContext;
import jakarta.xml.bind.JAXBException;
import jakarta.xml.bind.Unmarshaller;
import java.io.File;
import javax.xml.XMLConstants;
import javax.xml.validation.SchemaFactory;
import org.xml.sax.SAXException;

/** Question 4: XML -> Java objects (unmarshalling). */
public class Main {

    public static void main(String[] args) throws JAXBException, SAXException {
        File xml = new File("../output/availability.xml");
        File xsd = new File("../schemas/availability.xsd");

        Unmarshaller unmarshaller = JAXBContext
                .newInstance(AvailabilityRequest.class)
                .createUnmarshaller();

        // reject any XML that does not respect the XSD
        unmarshaller.setSchema(SchemaFactory
                .newInstance(XMLConstants.W3C_XML_SCHEMA_NS_URI)
                .newSchema(xsd));

        AvailabilityRequest request = (AvailabilityRequest) unmarshaller.unmarshal(xml);

        for (Product p : request.getProducts()) {
            System.out.println("Product " + p.getId() + " -> quantity " + p.getQuantity());
        }
    }
}
