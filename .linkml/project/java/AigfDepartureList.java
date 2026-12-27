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
  The places where FINOS's files break a statement of FINOS's own, at one commit.
**/
@Data
@EqualsAndHashCode(callSuper=false)
public class AigfDepartureList  {

  private List<AigfCategoryDeparture> categoryNotListed;
  private List<AigfCitationDeparture> supersededCitations;


}