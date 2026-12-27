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
  A use case whose category is one that usecase_categories in docs/_config.yml does not list.
**/
@Data
@EqualsAndHashCode(callSuper=false)
public class AigfCategoryDeparture  {

  private AigfUseCase departingPage;
  private String category;


}