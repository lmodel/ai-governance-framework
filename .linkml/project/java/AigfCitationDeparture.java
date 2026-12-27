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
  A page that cites entries marked superseded_by, which docs/_data/references/README.md says a page moves off.
**/
@Data
@EqualsAndHashCode(callSuper=false)
public class AigfCitationDeparture  {

  private AigfItem departingPage;
  private List<AigfLinkedEntry> cites;


}