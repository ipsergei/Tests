using IncidentDesk;

namespace IncidentDesk.Tests;

public class AdditionalTests
{
    [Fact]
    public void Reporter_sees_only_own_incidents_in_list()
    {
        var desk = new IncidentDeskService();
        var reporter1 = new User("reporter-1", "alpha", Role.Reporter);
        var reporter2 = new User("reporter-2", "alpha", Role.Reporter);

        var incident1 = desk.Create(reporter1, "First incident", Severity.Normal);
        var incident2 = desk.Create(reporter2, "Second incident", Severity.Normal);

        var list = desk.List(reporter1);

        Assert.Contains(list, item => item.Id == incident1.Id);
        Assert.DoesNotContain(list, item => item.Id == incident2.Id);
    }

    [Fact]
    public void Auditor_cannot_close_incident()
    {
        var desk = new IncidentDeskService();
        var reporter = new User("reporter-1", "alpha", Role.Reporter);
        var auditor = new User("auditor-1", "audit", Role.Auditor);

        var incident = desk.Create(reporter, "Server error", Severity.Critical);

        Assert.Throws<AccessDeniedException>(() => desk.Close(auditor, incident.Id));

        var saved = desk.Get(auditor, incident.Id);
        Assert.Equal(IncidentStatus.New, saved.Status);
        Assert.Equal(incident.Title, saved.Title);
    }

    [Fact]
    public void Reporter_cannot_rename_incident_in_progress()
    {
        var desk = new IncidentDeskService();
        var reporter = new User("reporter-1", "alpha", Role.Reporter);
        var responder = new User("responder-1", "alpha", Role.Responder);
        var coordinator = new User("coordinator-1", "alpha", Role.Coordinator);

        var incident = desk.Create(reporter, "Network error", Severity.Normal);

        desk.Assign(coordinator, incident.Id, responder);
        desk.Start(responder, incident.Id);

        Assert.Throws<InvalidIncidentStateException>(
            () => desk.Rename(reporter, incident.Id, "New title"));

        var saved = desk.Get(reporter, incident.Id);
        Assert.Equal("Network error", saved.Title);
        Assert.Equal(IncidentStatus.InProgress, saved.Status);
    }

    [Fact]
    public void Reporter_cannot_get_another_reporters_incident()
    {
        var desk = new IncidentDeskService();
        var reporter1 = new User("reporter-1", "alpha", Role.Reporter);
        var reporter2 = new User("reporter-2", "alpha", Role.Reporter);

        var incident = desk.Create(reporter1, "Private incident", Severity.Critical);

        Assert.Throws<AccessDeniedException>(
            () => desk.Get(reporter2, incident.Id));
    }
}