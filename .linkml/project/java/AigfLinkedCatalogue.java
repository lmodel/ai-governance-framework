package example;

/* metamodel_version: 1.12.0 */
/* version: v3 */
import java.net.URI;
import java.time.LocalDate;
import java.time.LocalTime;
import java.time.ZonedDateTime;
import java.util.List;
import lombok.*;

/**
  One edition of the framework in its linked form, where each page names the reference entries it cites by identifier.
**/
@Data
@EqualsAndHashCode(callSuper=false)
public class AigfLinkedCatalogue extends AigfCatalogue {

  private List<AigfLinkedEntry> referenceEntries;


}