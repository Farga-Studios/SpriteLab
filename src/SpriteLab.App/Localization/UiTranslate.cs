using Avalonia.Automation;
using Avalonia.Controls;
using Avalonia.LogicalTree;

namespace SpriteLab.App.Views;

internal static class UiTranslate
{
    // Capturar los literales del XAML antes de traducirlos evita traducir nombres y datos del usuario.
    public static Action Capture(Control root)
    {
        var labels = new List<Action>();
        void Remember(Func<string?> get, Action<string> set)
        {
            if (get() is not string source || !UiText.HasTranslation(source)) return;
            string previous = source;
            labels.Add(() =>
            {
                if (get() != previous) return;
                previous = UiText.T(source);
                set(previous);
            });
        }
        foreach (var node in root.GetLogicalDescendants().OfType<Control>().ToArray())
        {
            Remember(() => ToolTip.GetTip(node) as string, value => ToolTip.SetTip(node, value));
            Remember(() => AutomationProperties.GetName(node), value => AutomationProperties.SetName(node, value));
            switch (node)
            {
                case MenuItem menu: Remember(() => menu.Header as string, value => menu.Header = value); break;
                case Expander section: Remember(() => section.Header as string, value => section.Header = value); break;
                case TabItem tab: Remember(() => tab.Header as string, value => tab.Header = value); break;
                case ContentControl content: Remember(() => content.Content as string, value => content.Content = value); break;
                case TextBlock text when text.Name != "ProjectText": Remember(() => text.Text, value => text.Text = value); break;
                case TextBox input: Remember(() => input.Watermark, value => input.Watermark = value); break;
            }
        }
        return () => labels.ForEach(apply => apply());
    }
}
